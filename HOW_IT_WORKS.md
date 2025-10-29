# How This Job Finder Works

## The Free Solution (No APIs, No Cost)

Since reliable job APIs either cost money or don't exist for free, this tool uses a **hybrid approach** that's 100% free:

## What You Get

### 1. **50+ Direct Career Page Links** (Most Valuable!)
Direct links to check career pages manually at:
- LA28 Olympics & FIFA World Cup 2026
- Major stadiums (SoFi, Dodger, Rose Bowl, etc.)
- Cultural venues (Skirball, Getty, LACMA, etc.)
- Luxury hotels & resorts
- Event production companies
- Theme parks & unique venues

**Why this matters**: These pages show ALL current openings, updated in real-time. It's the most reliable way to see what's available.

### 2. **Pre-Built Search Links** (One-Click Access)
Click-to-search URLs for Indeed, LinkedIn, and Glassdoor with optimized search terms like:
- "catering sales manager Los Angeles"
- "event sales manager Orange County"
- "hospitality sales events Los Angeles"
- "banquet sales manager Los Angeles"
- "venue sales coordinator Los Angeles"

**Why this matters**: Instead of manually typing searches on each site, click one link and see hundreds of current jobs instantly.

### 3. **LinkedIn Job Scraper** (Some Actual Listings)
Pulls some actual job postings from LinkedIn's public job search.

**Why limited**: Most job sites now use JavaScript/dynamic loading that basic web scraping can't handle. They also actively block automated scrapers.

## The Reality of Job Scraping

### What Doesn't Work (And Why)
- ❌ **Indeed RSS Feeds**: Discontinued/unreliable
- ❌ **Web Scraping Indeed/Glassdoor**: Anti-bot measures block most requests
- ❌ **Company ATS Systems**: Require JavaScript/dynamic loading
- ❌ **Free Job APIs**: Don't exist or have tiny limits (10 calls/month)

### What Does Work
- ✅ **Direct career page links**: Always up-to-date
- ✅ **Pre-built search URLs**: See all current jobs with one click
- ✅ **Limited scraping**: Gets some results from LinkedIn

## How To Use This Tool

### Step 1: Run the Scraper
```bash
./run_job_search.sh
```

This generates a CSV file with 135+ entries.

### Step 2: Open the CSV
Open `catering_sales_jobs_TIMESTAMP.csv` in Excel or Google Sheets.

### Step 3: Use the Three Types of Links

**Type 1: Direct Career Pages**
- Source = "Direct Career Page"
- Click to visit the organization's career page
- Check for open positions manually
- Best for: Olympics, stadiums, museums, specific companies

**Type 2: Search Links**
- Source = "Search Link"
- Company says "Click to search Indeed/LinkedIn/Glassdoor"
- Click to see hundreds of current jobs for that search term
- Best for: Finding lots of options quickly

**Type 3: LinkedIn Listings**
- Source = "LinkedIn"
- These are actual job postings scraped from LinkedIn
- Direct application links included
- Best for: Immediate applications

## Pro Tips

1. **Start with Search Links**: Click the "SEARCH:" entries to see the most current jobs across all companies

2. **Check Direct Career Pages Weekly**: Companies like Olympics, stadiums, and museums post directly to their sites

3. **Filter by Source**: In Excel, filter by source to focus on one type at a time

4. **Use the Notes Column**: Track which you've applied to, interviewed with, etc.

5. **Run Weekly**: Job markets change fast - run this every few days to catch new postings

## Why This Approach Works

1. **No Cost**: Completely free, no API keys or subscriptions
2. **Most Comprehensive**: Covers 50+ organizations directly
3. **Always Current**: Search links show real-time results
4. **Time-Saving**: Pre-built searches save hours of manual searching
5. **Organized**: Everything in one spreadsheet

## Limitations & Alternatives

**Limitations**:
- Requires some manual clicking (search links and career pages)
- Can't auto-pull every job posting into the spreadsheet

**If you want fully automated**:
- Consider paid APIs like JSearch ($30/month) or SerpAPI
- Or hire a developer to build a custom scraper with Selenium (handles JavaScript)

**For now, this free approach gives you**:
- Direct access to 50+ employers
- One-click searches across major job boards
- Some actual job listings from LinkedIn
- All organized in one place
