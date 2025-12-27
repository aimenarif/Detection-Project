const { chromium } = require('playwright');
const readline = require('readline');

// Function to test a text-based claim
async function testClaim(claim) {
    // Handle time, date, or day-of-week-based claims in real-time
    if (claim.toLowerCase().includes('is today') || claim.toLowerCase().includes('is it') || claim.toLowerCase().includes('day')) {
        const currentDay = getCurrentDay();
        
        // Extract the day mentioned in the claim
        const dayMatch = claim.match(/is today (\w+)/i);
        if (dayMatch) {
            const claimDay = dayMatch[1].charAt(0).toUpperCase() + dayMatch[1].slice(1); // Capitalize first letter
            if (currentDay === claimDay) {
                return 'True';
            } else {
                return 'False';
            }
        }
    }

    // Launch the browser for general fact-checking claims
    const browser = await chromium.launch({ headless: false });
    const context = await browser.newContext();
    const page = await context.newPage();

    try {
        // Perform a search on multiple fact-checking websites
        const factCheckSites = [
            `https://www.snopes.com/?s=${encodeURIComponent(claim)}`,
            `https://www.factcheck.org/?s=${encodeURIComponent(claim)}`,
            `https://www.politifact.com/search/?q=${encodeURIComponent(claim)}`
        ];

        let resultFound = false;

        // Loop through the fact-checking sites
        for (let site of factCheckSites) {
            console.log(`Searching on: ${site}`);
            await page.goto(site, { timeout: 60000 });
            await page.waitForTimeout(2000); // Wait for results to load

            // Extract the full body content of the page
            const bodyText = await page.$eval('body', body => body.innerText.toLowerCase());

            // Check if the full body content contains keywords indicating truth or falsehood
            if (bodyText.includes('true') || bodyText.includes('verified') || bodyText.includes('fact check') || bodyText.includes('confirmed')) {
                return 'True';
            } else if (bodyText.includes('false') || bodyText.includes('debunked') || bodyText.includes('disproved')) {
                return 'False';
            }

            // If no clear result, mark as unable to verify
            resultFound = true;
        }

        // If no result is found, return "Unable to verify"
        if (!resultFound) {
            console.log('Unable to verify the claim based on fact-checking sites.');
            return 'Unable to verify';
        }
    } catch (error) {
        console.error('Error during search:', error);
        return 'An error occurred while verifying the claim.';
    } finally {
        // Close the browser
        await browser.close();
    }
}

// Get the current day of the week (real-time)
function getCurrentDay() {
    const currentDate = new Date();
    const daysOfWeek = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
    return daysOfWeek[currentDate.getDay()]; // Returns the name of the current day
}

// Set up readline for user input
const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

// Ask the user for a question
rl.question('Enter your claim (e.g., "Is today Monday?"): ', async (claim) => {
    const result = await testClaim(claim);
    console.log(`\nClaim: "${claim}"`);
    console.log(`Result: ${result}`);
    rl.close();
});

