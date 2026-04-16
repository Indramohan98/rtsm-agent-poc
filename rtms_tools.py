# rtms_tools.py
from playwright.async_api import async_playwright

# --- DUMMY TOOLS (you will adapt to real RTSM UI later) ---

async def register_subject(page):
    await page.click("text=New Subject")
    await page.fill("input#subject_id", "S001")
    await page.click("button#save")
    print("✅ Subject registered")


async def record_screening_visit(page):
    await page.click("text=Screening")
    await page.check("input#eligible")
    await page.click("button#save")
    print("✅ Screening visit recorded")


async def screen_fail_at_visit(page, visit_name="Screening"):
    await page.click(f"text={visit_name}")
    await page.click("button#screen_fail")
    print(f"✅ Screen fail at {visit_name}")


async def reverse_screen_fail(page):
    await page.click("button#reverse_screen_fail")
    print("✅ Screen fail reversed")


async def record_randomization_visit(page):
    await page.click("text=Randomization")
    await page.click("button#randomize")
    print("✅ Randomization visit recorded")


async def early_terminate_at_visit(page, visit_name="Visit 4"):
    await page.click(f"text={visit_name}")
    await page.click("button#early_terminate")
    print(f"✅ Early terminate at {visit_name}")


async def early_terminate_outside_visit(page):
    await page.click("button#early_terminate_outside")
    print("✅ Early terminate outside visit")


async def reverse_early_termination(page):
    await page.click("button#reverse_early_termination")
    print("✅ Early termination reversed")