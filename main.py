# main.py
import asyncio
from playwright.async_api import async_playwright
import ast
from llm_agent import generate_test_plan
from rtms_tools import (
    register_subject,
    record_screening_visit,
    screen_fail_at_visit,
    reverse_screen_fail,
    record_randomization_visit,
    early_terminate_at_visit,
    early_terminate_outside_visit,
    reverse_early_termination,
)

async def run_playwright_test(rtms_url, test_plan):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        # ---- LOGIN TO RTSM (adapt to your app) ----
        await page.goto(rtms_url)
        await page.fill("input#username", "test_user")
        await page.fill("input#password", "password")
        await page.click("button#login")
        await page.wait_for_load_state("networkidle")

        # ---- EXECUTE EACH STEP ----
        for step in test_plan:
            action = step["action"]

            if action == "register_subject":
                await register_subject(page)

            elif action == "record_screening_visit":
                await record_screening_visit(page)

            elif action == "screen_fail_at_visit":
                visit = step.get("visit")
                await screen_fail_at_visit(page, visit_name=visit)

            elif action == "reverse_screen_fail":
                await reverse_screen_fail(page)

            elif action == "record_randomization_visit":
                await record_randomization_visit(page)

            elif action == "early_terminate_at_visit":
                visit = step.get("visit")
                await early_terminate_at_visit(page, visit_name=visit)

            elif action == "early_terminate_outside_visit":
                await early_terminate_outside_visit(page)

            elif action == "reverse_early_termination":
                await reverse_early_termination(page)

            else:
                raise ValueError(f"Unknown action: {action}")

        # Keep browser open so you can see the final state
        await asyncio.sleep(5)
        await browser.close()


def main():
    # 1. Your study config (POC)
    study_config = {
        "study_type": "randomized",
        "arms": ["Arm A", "Arm B"],
        "products": {
            "Arm A": "Product 1",
            "Arm B": "Product 2"
        },
        "visits": ["Registration", "Screening", "Randomization", "Visit 4", "Visit 5"],
        "allowed_actions": {
            "screen_fail_at_visit": True,
            "screen_fail_outside_visit": True,
            "early_terminate_at_visit": True,
            "early_terminate_outside_visit": True,
        }
    }

    # 2. Agent (OpenAI) generates plan
    raw_plan = generate_test_plan(study_config)

    # 3. Parse Python‑style list (be careful; this is for POC only)
    # In production you’d want structured JSON and safer parsing.
    try:
        test_plan = ast.literal_eval(raw_plan)
    except Exception as e:
        print("Failed to parse plan:", e)
        return

    print("✅ Parsed test plan, will run with Playwright.")

    # 4. Run Playwright with the generated plan
    asyncio.run(
        run_playwright_test(
            rtms_url="http://localhost:8000",  # Replace with RTSM URL
            test_plan=test_plan
        )
    )


if __name__ == "__main__":
    main()