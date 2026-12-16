import os, sys, csv
from pathlib import Path
from playwright.sync_api import sync_playwright
url = sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('index.html').resolve().as_uri()
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv('CHROMIUM_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
    for w in (320,390,1440):
        page=browser.new_page(viewport={'width': w, 'height': 880}, reduced_motion='reduce')
        page.goto(url)
        panel=page.locator('#changed')
        assert panel.get_by_role('heading',name='What changed?').is_visible()
        base=page.locator('#count').inner_text()
        page.select_option('#basket','1')
        assert 'scope changed' in panel.inner_text()
        assert 'Observed candidates: 150 → 30' in panel.inner_text()
        page.select_option('#fee','8')
        assert 'scenario policy changed' in panel.inner_text()
        page.select_option('#basket','all')
        page.select_option('#sector','all')
        with page.expect_download() as info:
            page.locator('#csv').click()
        data=Path(info.value.path()).read_text().splitlines()
        assert 0 < len(data)-1==page.locator('#evidence li').count()==page.locator('#arc path').count()
        downloaded=list(csv.DictReader(data))
        for r in downloaded:
            assert int(r['fee'])<=8 and int(r['lots'])>=8 and int(r['drift'])<=42
            assert f"Equity {int(r['equity'])+1}" in page.locator('#evidence').inner_text()
        page.get_by_role('button',name='Reset baseline').focus()
        page.keyboard.press('Enter')
        panel.get_by_text('Reset: original baseline restored.').wait_for()
        assert page.locator('#count').inner_text()==base
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        if w==1440:
            print('Baseline',base)
            print(panel.inner_text())
    browser.close()
