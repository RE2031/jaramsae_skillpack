"""Exercise the AI draft form and renderer with a synthetic model response."""

import json
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from unittest.mock import patch

from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'app'))
import draft
import server


def main():
    reply = {
        'cover_lines': ['동네 책방에서', '책 고르는 법'],
        'eyebrow': '책방 산책',
        'cards': [{'title': f'책방 이야기 {i}', 'body': '직원이 책을 한 권 추천합니다.'} for i in range(1, 9)],
        'caption': '동네 책방에서 취향에 맞는 책을 골라보세요.',
    }
    with TemporaryDirectory() as directory:
        root = Path(directory)
        photo = root / 'photo.jpg'
        Image.new('RGB', (540, 675), '#708695').save(photo)
        runs = root / 'runs'
        with patch.object(server, 'OUT', root), patch.object(server, 'RUNS', runs), \
                patch.object(draft, 'request_copy', side_effect=['{}', json.dumps(reply)]) as model, \
                ThreadingHTTPServer(('127.0.0.1', 0), server.Handler) as httpd, sync_playwright() as playwright:
            worker = Thread(target=httpd.serve_forever, daemon=True)
            worker.start()
            try:
                browser = playwright.chromium.launch()
                page = browser.new_page()
                local_file = server.APP / 'static' / 'index.html'
                page.goto(local_file.as_uri())
                assert page.locator('#local-file-notice a').get_attribute('href') == 'http://127.0.0.1:8772/'
                page.locator('#local-file-notice').wait_for()
                assert model.call_count == 0

                page.goto(f'http://127.0.0.1:{httpd.server_port}')
                assert not page.locator('#local-file-notice').is_visible()
                assert page.get_by_role('checkbox').count() == 0
                page.locator('#displayName').fill('테스트 책방')
                page.locator('#activity').fill('독립서점 책 고르기')
                page.locator('#draft-notes').fill('직원이 책을 추천합니다.')
                page.locator('#card-count').select_option('9')
                assert page.locator('#card-count option').count() == 9
                page.locator('#next').click()
                assert page.locator('#review').is_hidden()
                for index in range(9):
                    assert page.locator(f'[data-slide="{index}"]').is_visible()
                    assert page.locator('[data-slide]:visible').count() == 1
                    page.locator(f'#file-{index}').set_input_files(photo)
                    page.locator(f'#shot-{index} img').wait_for()
                    page.locator(f'#desc-{index}').fill(f'장마다 다른 메모 {index}')
                    if index == 1:
                        page.locator('#previous').click()
                        assert page.locator('#desc-0').input_value() == '장마다 다른 메모 0'
                        page.locator('#next').click()
                        assert page.locator('#desc-1').input_value() == '장마다 다른 메모 1'
                        page.locator('[data-slide="1"] summary').click()
                        page.locator('#title-1').fill('직접 쓴 제목')
                    page.locator('#next').click()
                assert page.locator('#review').is_visible()
                assert page.locator('#preview-cards button:visible').count() == 8
                page.locator('[data-variant="overlay"]').click()
                page.locator('[data-card="8"]').click()
                assert page.locator('[data-card="8"]').get_attribute('aria-pressed') == 'true'

                with page.expect_response(lambda r: r.url.endswith('/api/render'), timeout=120000) as pending:
                    with page.expect_response(lambda r: r.url.endswith('/api/draft'), timeout=90000) as drafted:
                        page.locator('#draft').click()
                assert drafted.value.ok, drafted.value.text()
                assert 'photo' not in drafted.value.request.post_data_json
                assert 'slides' not in drafted.value.request.post_data_json
                assert drafted.value.request.post_data_json['descriptions'][8] == '장마다 다른 메모 8'
                assert model.call_count == 2
                assert '제작 스킬과 디자인 규칙' in model.call_args.args[0]
                assert page.locator('#title-0').input_value() == '\n'.join(reply['cover_lines'])
                assert page.locator('#title-1').input_value() == '직접 쓴 제목'
                assert page.locator('#body-8').input_value() == reply['cards'][7]['body']
                assert page.locator('#caption').input_value() == reply['caption']
                result = pending.value.json()
                assert result['ok'], result
                assert result['caption'] == reply['caption']
                assert all('owned' not in slide for slide in pending.value.request.post_data_json['slides'])
                page.locator('#results .thumb img').first.wait_for()
                artifacts = runs / result['runId'] / 'editions' / 'overlay'
                assert len(list((artifacts / 'png').glob('*.png'))) == 9
                page.goto(f'http://127.0.0.1:{httpd.server_port}'+result['editor'])
                assert page.locator('.version .cell').count() == 9
                assert reply['caption'] in (artifacts / 'captions.md').read_text(encoding='utf-8')
                assert '사용자 제공 사진' in (artifacts / 'sources.md').read_text(encoding='utf-8')
                assert '출처 | 사용자 제공' in (artifacts / 'editable' / 'index.html').read_text(encoding='utf-8')
                browser.close()
            finally:
                httpd.shutdown()
                worker.join()
    print('STUDIO_DRAFT_TEST_PASSED')


if __name__ == '__main__':
    main()
