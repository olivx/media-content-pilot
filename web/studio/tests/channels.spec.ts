import { expect, test, type Page } from "@playwright/test";

async function profile(page: Page, name: string) {
  await page.locator('[name="name"]').fill(name);
  await page.locator('[name="audience"]').fill("Independent creators");
  await page.locator('[name="language"]').fill("Portuguese");
}

test("save and reopen independent channels and production drafts", async ({
  page,
}) => {
  const suffix = Date.now();
  const first = "First " + suffix;
  const second = "Second " + suffix;
  const button = (name: string) =>
    page.getByRole("button", { name, exact: true });
  await page.goto("http://127.0.0.1:5173/");
  await expect(page.getByRole("heading", { level: 1 })).toBeVisible();
  if (await button("+ New channel").isVisible())
    await button("+ New channel").click();
  await profile(page, first);
  const mode = page.locator('[name="mode"]');
  const minimum = page.locator('[name="min_seconds"]');
  const maximum = page.locator('[name="max_seconds"]');
  await expect(minimum).toHaveCount(0);
  await mode.selectOption("short-video@1");
  await expect(minimum).toHaveValue("15");
  await expect(maximum).toHaveValue("45");
  await minimum.fill("46");
  await button("Create channel").click();
  await expect(page.getByRole("alert")).toContainText("Minimum duration");
  await minimum.fill("20");
  await page.route(
    "**/api/channels",
    (route) =>
      route.fulfill({
        status: 503,
        json: { detail: "Storage unavailable." },
      }),
    { times: 1 },
  );
  await button("Create channel").click();
  await expect(page.getByRole("alert")).toContainText("Storage unavailable");
  await expect(page.locator('[name="name"]')).toHaveValue(first);
  await button("Create channel").click();
  await expect(page.locator("h1")).toHaveText(first);
  await button("+ New draft").click();
  await page.locator('[name="title"]').fill("A story");
  await button("Save draft").click();
  await page.getByRole("button", { name: /A story/ }).click();
  await page.locator('[name="title"]').fill("Revised episode");
  await button("Save changes").click();
  await expect(page.getByText("Revised episode")).toBeVisible();
  await button("+ New channel").click();
  await profile(page, second);
  await button("Create channel").click();
  await expect(page.locator("h1")).toHaveText(second);
  await expect(page.getByText("No drafts yet")).toBeVisible();
  await button("Edit channel").click();
  await expect(mode).toHaveValue("");
  await mode.selectOption("illustrated-document@1");
  await expect(minimum).toHaveCount(0);
  await expect(page.locator('[name="voice"]')).toHaveCount(0);
  await button("Save changes").click();
  await expect(page.locator(".hero")).toContainText("Printable booklet");
  await button("Edit channel").click();
  await mode.selectOption("short-video@1");
  await expect(minimum).toHaveValue("15");
  await maximum.fill("60");
  await button("Save changes").click();
  await expect(page.locator(".hero")).toContainText("15–60 s");
  await page.setViewportSize({ width: 390, height: 844 });
  await page.reload();
  await expect(page.locator("h1")).toHaveText(second);
  await page.getByRole("button", { name: new RegExp(first) }).click();
  await expect(page.locator(".hero")).toContainText("20–45 s");
  await button("Edit channel").click();
  await mode.selectOption("narrated-video@1");
  await expect(minimum).toHaveValue("480");
  await expect(maximum).toHaveValue("720");
  await mode.selectOption("");
  await button("Save changes").click();
  await expect(page.locator(".hero p")).toHaveText("Portuguese");
  await page.reload();
  await expect(page.getByText("Revised episode")).toBeVisible();
});
