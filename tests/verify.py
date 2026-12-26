from pathlib import Path
from playwright.sync_api import sync_playwright
import math, json, re, time
ROOT=Path(__file__).resolve().parents[1]
def run():
    checks=[]
    def ck(value,name):
        assert value,name
        checks.append(name)
    with sync_playwright() as p:
        try:
            browser=p.chromium.launch(channel="msedge",headless=True)
        except Exception:
            browser=p.chromium.launch(headless=True)
        for width,height in [(1366,768),(390,844),(320,640)]:
            page=browser.new_page(viewport={"width":width,"height":height},has_touch=width<500,
                                  reduced_motion="reduce")
            errors=[]; external=[]
            page.on("pageerror", lambda error:errors.append(str(error)))
            page.on("request",lambda req:external.append(req.url) if req.url.startswith(("http://","https://")) else None)
            page.goto((ROOT/"index.html").as_uri())
            page.locator("svg polygon").first.wait_for()
            page.wait_for_timeout(100)
            prefix=str(width)
            ck(page.locator("h1").inner_text()=="微积分可视化实验室",prefix+" labels")
            ck(page.locator("#play").inner_text()=="继续动画",prefix+" reduced motion")
            bounds=page.evaluate("({scroll:document.documentElement.scrollWidth,client:document.documentElement.clientWidth})")
            ck(bounds["scroll"]<=bounds["client"],prefix+" no horizontal scroll")
            a,b=page.locator("#ringshow input").all()
            a.fill("90")
            b.fill("2")
            ck(page.locator("#ringshow output").first.inner_text()=="90°",prefix+" angle")
            ck(page.locator("#ringshow div[aria-live]").inner_text().endswith("5π"),prefix+" annulus area")
            for radius in [0,0.5,1.2,2.9]:
                b.fill(str(radius))
                shown=re.search(r"([0-9.]+)π",page.locator("#ringshow div[aria-live]").inner_text()).group(1)
                ck(abs(float(shown)-(9-radius**2))<0.011,prefix+f" annulus r={radius}")
            slider=page.locator("#taildemo input")
            for power in [2,1]:
                target=page.locator("#taildemo button").nth(2-power)
                target.tap() if width<500 else target.click()
                ck(target.get_attribute("aria-pressed")=="true",prefix+f" curve mode {power}")
                for end in [1,4,20]:
                    slider.fill(str(end))
                    shown=float(re.search(r"[0-9]+\.[0-9]+",page.locator("#taildemo div[aria-live]").inner_text()).group())
                    expected=1-1/end if power==2 else math.log(end)
                    ck(abs(shown-expected)<0.0001,prefix+f" curve {power}, b={end}")
            page.locator("#play").click()
            ck(page.locator("#play").inner_text()=="暂停",prefix+" play")
            before=a.input_value()
            page.wait_for_timeout(300)
            ck(a.input_value()!=before,prefix+" animation moves")
            page.locator("#play").click()
            before=a.input_value()
            page.wait_for_timeout(150)
            ck(a.input_value()==before,prefix+" pause")
            ck(not errors,prefix+" no JS errors")
            ck(not external,prefix+" no network dependencies")
            page.close()
        browser.close()
    evidence={"passed":len(checks),"checks":checks,"browser":"Windows Chromium (Microsoft Edge channel preferred)","physical_mobile":"Not tested; mobile viewports use touch emulation."}
    (ROOT/"docs").mkdir(exist_ok=True)
    (ROOT/"docs"/"test-evidence.json").write_text(json.dumps(evidence,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"PASS: {len(checks)} browser checks")
if __name__=="__main__": run()
