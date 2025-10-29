# Catering & Events Sales Job Finder

This tool automatically searches multiple job sites for catering and events sales opportunities in the Greater Los Angeles area.

## Quick Start

### 1. Install Python (if needed)
Check if you have Python installed:
```bash
python3 --version
```

If not installed, download from: https://www.python.org/downloads/

### 2. Setup (First Time Only)
Open Terminal, navigate to this folder, and run:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Run the Job Scraper
Every time you want to search for jobs:
```bash
source venv/bin/activate
python3 catering_sales_job_finder.py
```

The script will:
- Search Indeed, LinkedIn, Glassdoor, jobs.art (arts/cultural venues), and hospitality sites
- Look for catering, events, banquet, conference, and hospitality sales roles
- Cover Los Angeles, Orange County, Ventura, Riverside, and San Bernardino counties
- Include direct career page links for 50+ organizations including:
  - Luxury hotels (Four Seasons, Ritz-Carlton, Peninsula, etc.)
  - Cultural venues (Skirball, Getty, LACMA, Natural History Museum, etc.)
  - Major events (LA28 Olympics, FIFA World Cup 2026)
  - Stadiums & Arenas (SoFi, Dodger Stadium, Rose Bowl, Honda Center, etc.)
  - Entertainment venues (Hollywood Bowl, Greek Theatre, The Forum)
  - Event production & catering companies (Wolfgang Puck, Patina, Levy, etc.)
  - Theme parks (Disneyland, Universal Studios, Knott's)
  - Unique venues (Queen Mary, LA Zoo, Descanso Gardens, etc.)
- Generate a CSV file with all opportunities

## Output

The script creates a CSV file named `catering_sales_jobs_TIMESTAMP.csv` with:
- Job title
- Company name
- Location
- Source (where it was found)
- Application URL
- Date found
- Notes column (for your sister to add comments)

## Customization

To modify search parameters, edit `catering_sales_job_finder.py`:

- **Line 20-26**: Add/remove locations
- **Line 28-39**: Add/remove job titles to search for
- **Line 41-46**: Add/remove keywords
- **Line 236-296**: Add/remove premium venue career pages

## Troubleshooting

**"Module not found" errors**: Run `pip3 install -r requirements.txt` again

**Few results returned**: Job sites sometimes block automated requests. The script includes:
- Rate limiting (waits between requests)
- Direct career page links that always work
- User agent headers to appear like a browser

**Want more results**: Run the script multiple times throughout the day, or modify the limits on:
- Line 64: `job_cards[:5]` - increase the 5 to get more results per search

## Notes

- The script is conservative to avoid being blocked by job sites
- Premium hotel/venue career pages are the most reliable sources
- LinkedIn and Indeed may limit results - this is normal
- Run the script every few days to catch new postings
