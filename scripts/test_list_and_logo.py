"""Summary-list body slides and the optional cover logo, on light synthetic photos."""
import json
import tempfile
from pathlib import Path
from PIL import Image
from render import build, render
from export_editor_selection import export

ITEMS = ['돗자리', '물티슈', '보조배터리', '선크림', '얇은 담요', '밴드', '쓰레기봉투']

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    for i in range(4):
        Image.new('RGB', (900, 1125), (246 - i * 4, 240, 232)).save(root / f'light{i}.png')
    logo = Image.new('RGBA', (600, 200), (0, 0, 0, 0))
    logo.paste((173, 81, 68, 255), (40, 40, 560, 160))
    logo.save(root / 'logo.png')
    slides = []
    for i in range(4):
        slide = {'title': '데이트 준비물\n체크리스트.ZIP' if i == 0 else f'준비물 {i}',
                 'body': '' if i in (0, 2) else '저장해 두고 전날 확인해요.',
                 'layout': 'fullbleed-photo', 'eyebrow': '저장 필수', 'image': f'light{i}.png',
                 'image_approved': True, 'image_kind': 'provided', 'image_source': '직접 제공',
                 'image_credit': '직접 제공'}
        if i:
            slide['items'] = ITEMS[: 3 + i] if i < 3 else ITEMS
            slide['list_style'] = 'check' if i == 2 else 'number'
        slides.append(slide)
    base = {'display_name': '챙겼어?', 'goal': 'test', 'style': 'bold-photo-editorial', 'logo': 'logo.png',
            'brand': {'primary': '#201a18', 'background': '#f9eee0', 'accent': '#ad5144'}, 'draft': True,
            'posts': [{'category': '데이트', 'purpose': 'test', 'caption': 'fixture', 'hashtags': [], 'slides': slides}]}
    for case, extra in [('article', {}), ('playful', {'body_style': 'playful'}), ('overlay', {'body_style': 'overlay'}),
                        ('video', {'body_style': 'video'}), ('interview', {'body_style': 'interview'})]:
        for mode in ['logo', 'logo-text']:
            data = json.loads(json.dumps(base)) | extra | {'cover_brand': mode}
            source = root / 'feed.json'
            source.write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
            out = root / f'{case}-{mode}'
            build(source, out)
            assert render(out, None), (out / 'review-report.json').read_text(encoding='utf-8')
            markup = (out / 'editable/index.html').read_text(encoding='utf-8')
            assert markup.count('class="item-list') == 3 and 'list-check' in markup and 'list-long' in markup
            assert 'class="brand-logo"' in markup and ('<span>챙겼어?</span>' in markup) == (mode == 'logo-text')
            assert '놀이' not in markup and '기관' not in markup
    edits = [{'text': {}} for _ in slides]
    edits[1]['text']['.item-list'] = '첫 줄\n둘째 줄\n셋째 줄'
    edits[0]['text']['.cover-brand:not(.has-logo),.cover-brand > span'] = '챙겼어'
    export(root / 'overlay-logo-text/editable/index.html', root / 'exported', edits=edits)
    assert len(list((root / 'exported').glob('slide-*.png'))) == 4
    data = json.loads(json.dumps(base)) | {'cover_brand': 'logo'}
    data.pop('logo')
    (root / 'feed.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    try:
        build(root / 'feed.json', root / 'missing-logo')
    except ValueError:
        pass
    else:
        raise AssertionError('cover logo without a logo file was accepted')
    print('LIST_AND_LOGO_TEST_PASSED')
