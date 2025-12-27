const { chromium } = require('playwright');

// Function to test a text-based claim
async function testClaim(claim) {
    // Launch the browser
    const browser = await chromium.launch({ headless: true });
    const context = await browser.newContext();
    const page = await context.newPage();

    // Perform a web search using Google
    await page.goto('https://www.google.com');
    await page.fill('input[name="q"]', claim);
    await page.press('input[name="q"]', 'Enter');

    // Wait for the search results to load
    await page.waitForSelector('h3');

    // Extract the first search result
    const firstResult = await page.$eval('h3', el => el.innerText);

    // Close the browser
    await browser.close();

    // Verify the claim based on the search result
    if (firstResult.toLowerCase().includes('yes') || firstResult.toLowerCase().includes('true')) {
        return true;
    } else if (firstResult.toLowerCase().includes('no') || firstResult.toLowerCase().includes('false')) {
        return false;
    } else {
        return 'Unable to verify the claim based on the search results.';
    }
}

// Example usage
(async () => {
    const claim = "Is today Friday?";
    const result = await testClaim(claim);
    console.log(`Claim: "${claim}"`);
    console.log(`Result: ${result}`);
})();
