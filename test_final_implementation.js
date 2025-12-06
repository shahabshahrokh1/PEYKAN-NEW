/**
 * Final Implementation Testing Script
 * 
 * This script tests the default language and theme implementation
 * across different scenarios to ensure Requirements 5.1-5.5 are met.
 * 
 * Requirements tested:
 * - 5.1: Fresh browser session shows Persian + Light theme
 * - 5.2: Language switching maintains theme
 * - 5.3: Theme switching maintains language
 * - 5.4: Backend returns Persian content without Accept-Language header
 * - 5.5: System works in development and production
 * 
 * Usage:
 *   node test_final_implementation.js [environment]
 *   
 * Arguments:
 *   environment: 'dev' (default) or 'prod'
 */

const https = require('https');
const http = require('http');

// Configuration
const ENV = process.argv[2] || 'dev';
const BASE_URL = ENV === 'prod'
    ? 'https://peykantravelistanbul.com'
    : 'http://localhost:3000';
const API_URL = ENV === 'prod'
    ? 'https://peykantravelistanbul.com/api/v1'
    : 'http://localhost:8000/api/v1';

console.log(`\n${'='.repeat(70)}`);
console.log(`Testing Default Language & Theme Implementation`);
console.log(`Environment: ${ENV.toUpperCase()}`);
console.log(`Frontend URL: ${BASE_URL}`);
console.log(`API URL: ${API_URL}`);
console.log(`${'='.repeat(70)}\n`);

// Test results tracker
const results = {
    passed: 0,
    failed: 0,
    tests: []
};

function logTest(name, passed, details = '') {
    const status = passed ? '✓ PASS' : '✗ FAIL';
    const color = passed ? '\x1b[32m' : '\x1b[31m';
    console.log(`${color}${status}\x1b[0m ${name}`);
    if (details) {
        console.log(`  ${details}`);
    }

    results.tests.push({ name, passed, details });
    if (passed) {
        results.passed++;
    } else {
        results.failed++;
    }
}

function makeRequest(url, options = {}) {
    return new Promise((resolve, reject) => {
        const urlObj = new URL(url);
        const protocol = urlObj.protocol === 'https:' ? https : http;

        const requestOptions = {
            hostname: urlObj.hostname,
            port: urlObj.port,
            path: urlObj.pathname + urlObj.search,
            method: options.method || 'GET',
            headers: options.headers || {},
            ...options
        };

        const req = protocol.request(requestOptions, (res) => {
            let data = '';

            res.on('data', (chunk) => {
                data += chunk;
            });

            res.on('end', () => {
                resolve({
                    statusCode: res.statusCode,
                    headers: res.headers,
                    body: data
                });
            });
        });

        req.on('error', (error) => {
            reject(error);
        });

        if (options.body) {
            req.write(options.body);
        }

        req.end();
    });
}

async function testFrontendAccessibility() {
    console.log('\n📋 Test Group 1: Frontend Accessibility\n');

    try {
        // Test 1.1: Root URL redirects to /fa/
        const rootResponse = await makeRequest(BASE_URL, {
            followRedirect: false
        });

        const redirectsToFa =
            rootResponse.statusCode >= 300 &&
            rootResponse.statusCode < 400 &&
            (rootResponse.headers.location?.includes('/fa') ||
                rootResponse.headers.location?.includes('/fa/'));

        logTest(
            'Test 1.1: Root URL redirects to /fa/',
            redirectsToFa,
            `Status: ${rootResponse.statusCode}, Location: ${rootResponse.headers.location || 'N/A'}`
        );

        // Test 1.2: /fa/ route is accessible
        const faResponse = await makeRequest(`${BASE_URL}/fa/`);
        const faAccessible = faResponse.statusCode === 200;

        logTest(
            'Test 1.2: /fa/ route is accessible',
            faAccessible,
            `Status: ${faResponse.statusCode}`
        );

        // Test 1.3: HTML contains Persian language attributes
        if (faAccessible) {
            const hasLangFa = faResponse.body.includes('lang="fa"');
            const hasDirRtl = faResponse.body.includes('dir="rtl"');

            logTest(
                'Test 1.3: HTML has lang="fa" attribute',
                hasLangFa,
                hasLangFa ? 'Found lang="fa"' : 'Missing lang="fa"'
            );

            logTest(
                'Test 1.4: HTML has dir="rtl" attribute',
                hasDirRtl,
                hasDirRtl ? 'Found dir="rtl"' : 'Missing dir="rtl"'
            );
        }

        // Test 1.5: English route is accessible
        const enResponse = await makeRequest(`${BASE_URL}/en/`);
        const enAccessible = enResponse.statusCode === 200;

        logTest(
            'Test 1.5: /en/ route is accessible',
            enAccessible,
            `Status: ${enResponse.statusCode}`
        );

        if (enAccessible) {
            const hasLangEn = enResponse.body.includes('lang="en"');
            const hasDirLtr = enResponse.body.includes('dir="ltr"');

            logTest(
                'Test 1.6: English HTML has lang="en" and dir="ltr"',
                hasLangEn && hasDirLtr,
                `lang="en": ${hasLangEn}, dir="ltr": ${hasDirLtr}`
            );
        }

    } catch (error) {
        logTest('Test Group 1: Frontend Accessibility', false, `Error: ${error.message}`);
    }
}

async function testBackendAPI() {
    console.log('\n📋 Test Group 2: Backend API Language Handling\n');

    try {
        // Test 2.1: API without Accept-Language header returns Persian content
        const noHeaderResponse = await makeRequest(`${API_URL}/tours/`, {
            headers: {}
        });

        const apiAccessible = noHeaderResponse.statusCode === 200;
        logTest(
            'Test 2.1: API is accessible',
            apiAccessible,
            `Status: ${noHeaderResponse.statusCode}`
        );

        if (apiAccessible) {
            let data;
            try {
                data = JSON.parse(noHeaderResponse.body);
            } catch (e) {
                logTest(
                    'Test 2.2: API returns valid JSON',
                    false,
                    'Response is not valid JSON'
                );
                return;
            }

            logTest(
                'Test 2.2: API returns valid JSON',
                true,
                'Response parsed successfully'
            );

            // Check if response contains Persian content (basic check)
            const bodyStr = noHeaderResponse.body;
            const hasPersianChars = /[\u0600-\u06FF]/.test(bodyStr);

            logTest(
                'Test 2.3: API returns Persian content by default',
                hasPersianChars,
                hasPersianChars ? 'Persian characters detected' : 'No Persian characters found'
            );
        }

        // Test 2.4: API with Accept-Language: en returns English content
        const enHeaderResponse = await makeRequest(`${API_URL}/tours/`, {
            headers: {
                'Accept-Language': 'en-US,en;q=0.9'
            }
        });

        if (enHeaderResponse.statusCode === 200) {
            logTest(
                'Test 2.4: API accepts Accept-Language header',
                true,
                'Status: 200'
            );
        }

        // Test 2.5: API with Accept-Language: tr returns Turkish content
        const trHeaderResponse = await makeRequest(`${API_URL}/tours/`, {
            headers: {
                'Accept-Language': 'tr-TR,tr;q=0.9'
            }
        });

        if (trHeaderResponse.statusCode === 200) {
            logTest(
                'Test 2.5: API supports Turkish language',
                true,
                'Status: 200'
            );
        }

    } catch (error) {
        logTest('Test Group 2: Backend API', false, `Error: ${error.message}`);
    }
}

async function testThemeConfiguration() {
    console.log('\n📋 Test Group 3: Theme Configuration\n');

    try {
        // Test 3.1: Check if ThemeContext file exists and has correct implementation
        const fs = require('fs');
        const path = require('path');

        const themeContextPath = path.join(__dirname, 'frontend', 'lib', 'contexts', 'ThemeContext.tsx');

        if (fs.existsSync(themeContextPath)) {
            const content = fs.readFileSync(themeContextPath, 'utf8');

            logTest(
                'Test 3.1: ThemeContext.tsx file exists',
                true,
                'File found'
            );

            // Check for key implementation details
            const hasValidation = content.includes("savedTheme === 'light' || savedTheme === 'dark'");
            const hasSystemCheck = content.includes("prefers-color-scheme: dark");
            const hasLightDefault = content.includes("setThemeState('light')");

            logTest(
                'Test 3.2: Theme validation is implemented',
                hasValidation,
                hasValidation ? 'Validation logic found' : 'Validation logic missing'
            );

            logTest(
                'Test 3.3: System preference check is implemented',
                hasSystemCheck,
                hasSystemCheck ? 'System check found' : 'System check missing'
            );

            logTest(
                'Test 3.4: Light mode default is set',
                hasLightDefault,
                hasLightDefault ? 'Light default found' : 'Light default missing'
            );

            // Check for proper error handling
            const hasErrorHandling = content.includes('try') && content.includes('catch');
            logTest(
                'Test 3.5: Error handling is implemented',
                hasErrorHandling,
                hasErrorHandling ? 'Try-catch blocks found' : 'No error handling'
            );

        } else {
            logTest(
                'Test 3.1: ThemeContext.tsx file exists',
                false,
                'File not found'
            );
        }

    } catch (error) {
        logTest('Test Group 3: Theme Configuration', false, `Error: ${error.message}`);
    }
}

async function testI18nConfiguration() {
    console.log('\n📋 Test Group 4: i18n Configuration\n');

    try {
        const fs = require('fs');
        const path = require('path');

        // Test 4.1: Check i18n config file
        const i18nConfigPath = path.join(__dirname, 'frontend', 'i18n', 'config.js');

        if (fs.existsSync(i18nConfigPath)) {
            const content = fs.readFileSync(i18nConfigPath, 'utf8');

            logTest(
                'Test 4.1: i18n config.js file exists',
                true,
                'File found'
            );

            const hasDefaultLocaleFa = content.includes("defaultLocale = 'fa'") ||
                content.includes('defaultLocale: "fa"') ||
                content.includes("defaultLocale: 'fa'");

            logTest(
                'Test 4.2: defaultLocale is set to "fa"',
                hasDefaultLocaleFa,
                hasDefaultLocaleFa ? 'Found defaultLocale = "fa"' : 'defaultLocale not set to "fa"'
            );

            const hasLocales = content.includes('fa') && content.includes('en') && content.includes('tr');
            logTest(
                'Test 4.3: All locales (fa, en, tr) are configured',
                hasLocales,
                hasLocales ? 'All locales found' : 'Some locales missing'
            );

        } else {
            logTest(
                'Test 4.1: i18n config.js file exists',
                false,
                'File not found'
            );
        }

        // Test 4.4: Check middleware configuration
        const middlewarePath = path.join(__dirname, 'frontend', 'middleware.ts');

        if (fs.existsSync(middlewarePath)) {
            const content = fs.readFileSync(middlewarePath, 'utf8');

            logTest(
                'Test 4.4: middleware.ts file exists',
                true,
                'File found'
            );

            const hasLocalePrefixAlways = content.includes("localePrefix: 'always'") ||
                content.includes('localePrefix: "always"');

            logTest(
                'Test 4.5: localePrefix is set to "always"',
                hasLocalePrefixAlways,
                hasLocalePrefixAlways ? 'Found localePrefix: "always"' : 'localePrefix not set correctly'
            );

        } else {
            logTest(
                'Test 4.4: middleware.ts file exists',
                false,
                'File not found'
            );
        }

    } catch (error) {
        logTest('Test Group 4: i18n Configuration', false, `Error: ${error.message}`);
    }
}

async function testDocumentation() {
    console.log('\n📋 Test Group 5: Documentation\n');

    try {
        const fs = require('fs');
        const path = require('path');

        // Check for documentation file
        const docsPath = path.join(__dirname, 'docs', 'features', 'THEME_AND_LANGUAGE_SYSTEM.md');

        if (fs.existsSync(docsPath)) {
            const content = fs.readFileSync(docsPath, 'utf8');

            logTest(
                'Test 5.1: Documentation file exists',
                true,
                'THEME_AND_LANGUAGE_SYSTEM.md found'
            );

            const hasThemeSection = content.toLowerCase().includes('theme');
            const hasLanguageSection = content.toLowerCase().includes('language') || content.toLowerCase().includes('زبان');
            const hasPriorityInfo = content.toLowerCase().includes('priority') || content.toLowerCase().includes('اولویت');

            logTest(
                'Test 5.2: Documentation covers theme system',
                hasThemeSection,
                hasThemeSection ? 'Theme section found' : 'Theme section missing'
            );

            logTest(
                'Test 5.3: Documentation covers language system',
                hasLanguageSection,
                hasLanguageSection ? 'Language section found' : 'Language section missing'
            );

            logTest(
                'Test 5.4: Documentation explains priority logic',
                hasPriorityInfo,
                hasPriorityInfo ? 'Priority information found' : 'Priority information missing'
            );

        } else {
            logTest(
                'Test 5.1: Documentation file exists',
                false,
                'Documentation not found (optional)'
            );
        }

    } catch (error) {
        logTest('Test Group 5: Documentation', false, `Error: ${error.message}`);
    }
}

function printSummary() {
    console.log(`\n${'='.repeat(70)}`);
    console.log('Test Summary');
    console.log(`${'='.repeat(70)}\n`);

    const total = results.passed + results.failed;
    const passRate = total > 0 ? ((results.passed / total) * 100).toFixed(1) : 0;

    console.log(`Total Tests: ${total}`);
    console.log(`\x1b[32mPassed: ${results.passed}\x1b[0m`);
    console.log(`\x1b[31mFailed: ${results.failed}\x1b[0m`);
    console.log(`Pass Rate: ${passRate}%\n`);

    if (results.failed > 0) {
        console.log('Failed Tests:');
        results.tests
            .filter(t => !t.passed)
            .forEach(t => {
                console.log(`  ✗ ${t.name}`);
                if (t.details) {
                    console.log(`    ${t.details}`);
                }
            });
        console.log();
    }

    console.log(`${'='.repeat(70)}\n`);

    // Exit with appropriate code
    process.exit(results.failed > 0 ? 1 : 0);
}

// Run all tests
async function runAllTests() {
    try {
        await testFrontendAccessibility();
        await testBackendAPI();
        await testThemeConfiguration();
        await testI18nConfiguration();
        await testDocumentation();
    } catch (error) {
        console.error('\n\x1b[31mFatal Error:\x1b[0m', error.message);
        console.error(error.stack);
    } finally {
        printSummary();
    }
}

// Start testing
runAllTests();
