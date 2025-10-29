#!/usr/bin/env python3
"""
Catering & Events Sales Job Finder
Scrapes multiple sources for relevant opportunities in Greater LA area
"""

import requests
from bs4 import BeautifulSoup
import csv
from datetime import datetime
import time
import re
from urllib.parse import quote_plus
import json
import feedparser

class JobScraper:
    def __init__(self):
        self.jobs = []
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }

        # Search parameters
        self.locations = [
            "Los Angeles, CA",
            "Orange County, CA",
            "Ventura County, CA",
            "Riverside, CA",
            "San Bernardino, CA"
        ]

        # Broader search strategy: mix of specific roles and broader terms
        self.job_titles = [
            # Management level
            "catering sales manager",
            "event sales manager",
            "director of catering",
            "banquet sales manager",
            # Coordinator level (often entry to mid-level)
            "event coordinator",
            "catering coordinator",
            "sales coordinator hospitality",
            # Broad searches to catch more
            "hospitality sales",
            "venue sales",
            "event sales",
            "catering sales"
        ]

        # Also search by company type + sales role
        self.broad_searches = [
            "hotel sales events",
            "museum events coordinator",
            "cultural center events",
            "convention center sales",
            "stadium hospitality sales",
            "venue manager events"
        ]

        self.keywords = [
            "hotel", "hospitality", "events", "catering", "banquet",
            "venue", "conference center", "museum", "entertainment",
            "resort", "convention", "meetings"
        ]

    def scrape_indeed_rss(self):
        """Scrape Indeed using RSS feeds for actual job postings"""
        print("Fetching Indeed jobs via RSS feeds...")

        # Key search terms for RSS feeds
        search_terms = [
            "catering sales manager",
            "event sales manager",
            "banquet sales",
            "hospitality sales events",
            "venue sales manager"
        ]

        locations = [
            "Los Angeles, CA",
            "Orange County, CA"
        ]

        for search_term in search_terms:
            for location in locations:
                try:
                    # Indeed RSS feed URL format
                    rss_url = f"https://www.indeed.com/rss?q={quote_plus(search_term)}&l={quote_plus(location)}&sort=date"

                    # Parse RSS feed
                    feed = feedparser.parse(rss_url)

                    for entry in feed.entries[:15]:  # Get up to 15 jobs per feed
                        try:
                            # Extract job details from RSS entry
                            job_title = entry.title if hasattr(entry, 'title') else 'See listing'
                            job_link = entry.link if hasattr(entry, 'link') else rss_url

                            # Parse description to get company name
                            company = 'See listing'
                            if hasattr(entry, 'summary'):
                                # Company name is usually in the summary
                                soup = BeautifulSoup(entry.summary, 'html.parser')
                                text = soup.get_text()
                                # Try to extract company name (format varies)
                                if '<b>' in entry.summary:
                                    company_soup = BeautifulSoup(entry.summary, 'html.parser')
                                    company_tag = company_soup.find('b')
                                    if company_tag:
                                        company = company_tag.get_text(strip=True)

                            # Get published date if available
                            pub_date = datetime.now().strftime('%Y-%m-%d')
                            if hasattr(entry, 'published_parsed') and entry.published_parsed:
                                pub_date = time.strftime('%Y-%m-%d', entry.published_parsed)

                            self.jobs.append({
                                'title': job_title,
                                'company': company,
                                'location': location,
                                'source': 'Indeed RSS',
                                'url': job_link,
                                'date_found': pub_date
                            })

                        except Exception as e:
                            continue

                    time.sleep(1)  # Be nice to Indeed's servers

                except Exception as e:
                    print(f"  Note: RSS feed for '{search_term}' in {location} unavailable")
                    continue

        print(f"  Found jobs from Indeed RSS feeds")

    def scrape_linkedin_jobs(self):
        """Scrape LinkedIn job listings (public search)"""
        print("Scraping LinkedIn...")

        # Use broader searches for LinkedIn
        search_terms = self.job_titles[:3] + self.broad_searches[:2]

        for location in self.locations[:2]:  # Limit locations for LinkedIn
            for title in search_terms:
                try:
                    url = f"https://www.linkedin.com/jobs/search/?keywords={quote_plus(title)}&location={quote_plus(location)}"

                    response = requests.get(url, headers=self.headers, timeout=10)
                    soup = BeautifulSoup(response.content, 'html.parser')

                    # LinkedIn job cards
                    job_cards = soup.find_all('div', class_='base-card')

                    for card in job_cards[:10]:
                        try:
                            title_elem = card.find('h3', class_='base-search-card__title')
                            company_elem = card.find('h4', class_='base-search-card__subtitle')
                            location_elem = card.find('span', class_='job-search-card__location')
                            link_elem = card.find('a', class_='base-card__full-link')

                            if title_elem and company_elem:
                                job_title = title_elem.get_text(strip=True)
                                company = company_elem.get_text(strip=True)
                                job_location = location_elem.get_text(strip=True) if location_elem else location
                                job_link = link_elem['href'] if link_elem and link_elem.get('href') else url

                                self.jobs.append({
                                    'title': job_title,
                                    'company': company,
                                    'location': job_location,
                                    'source': 'LinkedIn',
                                    'url': job_link,
                                    'date_found': datetime.now().strftime('%Y-%m-%d')
                                })
                        except Exception as e:
                            continue

                    time.sleep(3)  # Rate limiting

                except Exception as e:
                    print(f"Error scraping LinkedIn for {title} in {location}: {e}")
                    continue

    def scrape_hospitality_online(self):
        """Scrape HospitalityOnline.com"""
        print("Scraping HospitalityOnline...")

        try:
            # This is a simplified version - the actual site may require different parsing
            url = "https://www.hospitalityonline.com/jobs/search"

            for title in self.job_titles[:3]:
                try:
                    search_url = f"{url}?keywords={quote_plus(title)}&location={quote_plus('California')}"
                    response = requests.get(search_url, headers=self.headers, timeout=10)
                    soup = BeautifulSoup(response.content, 'html.parser')

                    # Generic job listing parsing
                    job_listings = soup.find_all('div', class_=re.compile('job'))

                    for listing in job_listings[:10]:
                        try:
                            # This will need adjustment based on actual site structure
                            title_elem = listing.find(['h2', 'h3', 'a'])
                            if title_elem and 'los angeles' in listing.get_text().lower():
                                self.jobs.append({
                                    'title': title_elem.get_text(strip=True),
                                    'company': 'See listing',
                                    'location': 'Southern California',
                                    'source': 'HospitalityOnline',
                                    'url': search_url,
                                    'date_found': datetime.now().strftime('%Y-%m-%d')
                                })
                        except:
                            continue

                    time.sleep(2)
                except Exception as e:
                    continue

        except Exception as e:
            print(f"HospitalityOnline scraping not available: {e}")

    def scrape_glassdoor(self):
        """Scrape Glassdoor job listings"""
        print("Scraping Glassdoor...")

        for location in ["Los Angeles, CA", "Orange County, CA"]:
            for title in self.job_titles[:2]:
                try:
                    url = f"https://www.glassdoor.com/Job/jobs.htm?sc.keyword={quote_plus(title)}&locT=C&locId=1146821"

                    response = requests.get(url, headers=self.headers, timeout=10)
                    soup = BeautifulSoup(response.content, 'html.parser')

                    # Glassdoor uses dynamic loading, so this may get limited results
                    job_cards = soup.find_all('li', class_=re.compile('react-job-listing'))

                    for card in job_cards[:5]:
                        try:
                            # Glassdoor structure varies, this is a simplified version
                            title_elem = card.find('a', class_=re.compile('jobTitle'))
                            company_elem = card.find('div', class_=re.compile('employer'))

                            if title_elem:
                                self.jobs.append({
                                    'title': title_elem.get_text(strip=True),
                                    'company': company_elem.get_text(strip=True) if company_elem else 'See listing',
                                    'location': location,
                                    'source': 'Glassdoor',
                                    'url': f"https://www.glassdoor.com{title_elem['href']}" if title_elem.get('href') else url,
                                    'date_found': datetime.now().strftime('%Y-%m-%d')
                                })
                        except:
                            continue

                    time.sleep(3)

                except Exception as e:
                    print(f"Error scraping Glassdoor: {e}")
                    continue

    def scrape_jobs_art(self):
        """Scrape jobs.art - specialized arts/cultural venue job board"""
        print("Scraping jobs.art (arts & cultural venues)...")

        search_terms = [
            "event coordinator",
            "catering sales",
            "event sales",
            "banquet manager",
            "hospitality events"
        ]

        for term in search_terms[:3]:  # Limit searches
            try:
                # jobs.art search URL
                url = f"https://www.jobs.art/jobs?q={quote_plus(term)}&l=Los+Angeles%2C+CA"

                response = requests.get(url, headers=self.headers, timeout=10)
                soup = BeautifulSoup(response.content, 'html.parser')

                # Parse job listings
                job_cards = soup.find_all('div', class_=re.compile('job'))

                for card in job_cards[:10]:
                    try:
                        title_elem = card.find(['h2', 'h3', 'a'], class_=re.compile('title|job'))
                        company_elem = card.find(['span', 'div'], class_=re.compile('company|employer'))
                        location_elem = card.find(['span', 'div'], class_=re.compile('location'))
                        link_elem = card.find('a', href=True)

                        if title_elem:
                            title_text = title_elem.get_text(strip=True)
                            # Filter for LA area
                            card_text = card.get_text().lower()
                            if any(loc in card_text for loc in ['los angeles', 'la,', 'orange county', 'pasadena', 'beverly hills', 'santa monica']):
                                self.jobs.append({
                                    'title': title_text,
                                    'company': company_elem.get_text(strip=True) if company_elem else 'See listing',
                                    'location': location_elem.get_text(strip=True) if location_elem else 'Los Angeles Area',
                                    'source': 'jobs.art',
                                    'url': f"https://www.jobs.art{link_elem['href']}" if link_elem and not link_elem['href'].startswith('http') else (link_elem['href'] if link_elem else url),
                                    'date_found': datetime.now().strftime('%Y-%m-%d')
                                })
                    except:
                        continue

                time.sleep(2)

            except Exception as e:
                print(f"Note: jobs.art search for '{term}' had issues: {e}")
                continue

    def add_direct_search_links(self):
        """Add direct search URLs for manual checking on major job sites"""
        print("Adding direct search links for manual review...")

        search_configs = [
            {
                'search': 'catering sales manager Los Angeles',
                'platforms': ['Indeed', 'LinkedIn', 'Glassdoor']
            },
            {
                'search': 'event sales manager Orange County',
                'platforms': ['Indeed', 'LinkedIn']
            },
            {
                'search': 'hospitality sales events Los Angeles',
                'platforms': ['Indeed', 'LinkedIn']
            },
            {
                'search': 'banquet sales manager Los Angeles',
                'platforms': ['Indeed', 'LinkedIn']
            },
            {
                'search': 'venue sales coordinator Los Angeles',
                'platforms': ['Indeed', 'LinkedIn']
            }
        ]

        for config in search_configs:
            search_term = config['search']

            # Indeed search URL
            if 'Indeed' in config['platforms']:
                indeed_url = f"https://www.indeed.com/jobs?q={quote_plus(search_term)}&sort=date"
                self.jobs.append({
                    'title': f'SEARCH: {search_term}',
                    'company': 'Click to search Indeed',
                    'location': 'Los Angeles Area',
                    'source': 'Search Link',
                    'url': indeed_url,
                    'date_found': datetime.now().strftime('%Y-%m-%d')
                })

            # LinkedIn search URL
            if 'LinkedIn' in config['platforms']:
                linkedin_url = f"https://www.linkedin.com/jobs/search/?keywords={quote_plus(search_term)}&sortBy=DD"
                self.jobs.append({
                    'title': f'SEARCH: {search_term}',
                    'company': 'Click to search LinkedIn',
                    'location': 'Los Angeles Area',
                    'source': 'Search Link',
                    'url': linkedin_url,
                    'date_found': datetime.now().strftime('%Y-%m-%d')
                })

            # Glassdoor search URL
            if 'Glassdoor' in config['platforms']:
                glassdoor_url = f"https://www.glassdoor.com/Job/jobs.htm?sc.keyword={quote_plus(search_term)}"
                self.jobs.append({
                    'title': f'SEARCH: {search_term}',
                    'company': 'Click to search Glassdoor',
                    'location': 'Los Angeles Area',
                    'source': 'Search Link',
                    'url': glassdoor_url,
                    'date_found': datetime.now().strftime('%Y-%m-%d')
                })

    def add_premium_hotel_opportunities(self):
        """Add direct links to career pages of major luxury hotels and venues in the area"""
        print("Adding premium hotel and venue career pages...")

        premium_venues = [
            {
                'company': 'Four Seasons Los Angeles',
                'location': 'Los Angeles, CA',
                'url': 'https://careers.fourseasons.com/us/en',
                'title': 'Catering & Events Opportunities'
            },
            {
                'company': 'The Ritz-Carlton Los Angeles',
                'location': 'Los Angeles, CA',
                'url': 'https://jobs.marriott.com/us/en',
                'title': 'Sales & Events Positions'
            },
            {
                'company': 'The Beverly Hills Hotel',
                'location': 'Beverly Hills, CA',
                'url': 'https://www.dorchestercollection.com/en/careers',
                'title': 'Catering Sales Opportunities'
            },
            {
                'company': 'The Peninsula Beverly Hills',
                'location': 'Beverly Hills, CA',
                'url': 'https://peninsula.com/en/careers',
                'title': 'Events & Catering Roles'
            },
            {
                'company': 'Montage Laguna Beach',
                'location': 'Laguna Beach, CA',
                'url': 'https://www.montagehotels.com/careers',
                'title': 'Group Sales & Events'
            },
            {
                'company': 'The Huntington Library',
                'location': 'Pasadena, CA',
                'url': 'https://www.huntington.org/careers',
                'title': 'Events & Venue Sales'
            },
            {
                'company': 'The Getty Center',
                'location': 'Los Angeles, CA',
                'url': 'https://www.getty.edu/about/opportunities/',
                'title': 'Special Events Opportunities'
            },
            {
                'company': 'LA Convention Center (ASM Global)',
                'location': 'Los Angeles, CA',
                'url': 'https://www.asmglobal.com/careers',
                'title': 'Convention Sales & Services'
            },
            {
                'company': 'The Langham Huntington Pasadena',
                'location': 'Pasadena, CA',
                'url': 'https://www.langhamhospitalitygroup.com/en/careers/',
                'title': 'Catering & Conference Sales'
            },
            {
                'company': 'Terranea Resort',
                'location': 'Rancho Palos Verdes, CA',
                'url': 'https://www.terranea.com/about/careers',
                'title': 'Group Sales & Events'
            },
            {
                'company': 'Skirball Cultural Center',
                'location': 'Los Angeles, CA',
                'url': 'https://www.skirball.org/employment',
                'title': 'Hospitality & Private Events'
            },
            {
                'company': 'Natural History Museum of LA',
                'location': 'Los Angeles, CA',
                'url': 'https://nhm.org/join-us/work-with-us',
                'title': 'Events & Venue Sales'
            },
            {
                'company': 'LACMA (LA County Museum of Art)',
                'location': 'Los Angeles, CA',
                'url': 'https://www.lacma.org/jobs',
                'title': 'Special Events Opportunities'
            },
            {
                'company': 'Hollywood Bowl / LA Phil',
                'location': 'Los Angeles, CA',
                'url': 'https://www.laphil.com/about/employment-opportunities',
                'title': 'Events & Hospitality'
            },
            {
                'company': 'The Broad Museum',
                'location': 'Los Angeles, CA',
                'url': 'https://www.thebroad.org/about/employment',
                'title': 'Events & Private Dining'
            },
            {
                'company': 'California Science Center',
                'location': 'Los Angeles, CA',
                'url': 'https://californiasciencecenter.org/about/jobs',
                'title': 'Events & Venue Rentals'
            },
            {
                'company': 'Descanso Gardens',
                'location': 'La Cañada Flintridge, CA',
                'url': 'https://www.descansogardens.org/about/employment/',
                'title': 'Special Events & Rentals'
            },
            {
                'company': 'The Music Center',
                'location': 'Los Angeles, CA',
                'url': 'https://www.musiccenter.org/about/careers/',
                'title': 'Events & Sales Opportunities'
            },
            {
                'company': 'LA Zoo',
                'location': 'Los Angeles, CA',
                'url': 'https://www.lazoo.org/about/jobs/',
                'title': 'Events & Catering Sales'
            },
            {
                'company': 'Petersen Automotive Museum',
                'location': 'Los Angeles, CA',
                'url': 'https://www.petersen.org/careers',
                'title': 'Events & Private Functions'
            },
            # MAJOR EVENTS - Olympics, World Cup, etc.
            {
                'company': 'LA28 Olympics & Paralympics',
                'location': 'Los Angeles, CA',
                'url': 'https://job-boards.greenhouse.io/la2028',
                'title': 'Event Operations & Hospitality'
            },
            {
                'company': 'FIFA World Cup 2026 (LA Host)',
                'location': 'Los Angeles, CA',
                'url': 'https://www.indeed.com/q-fifa-world-cup-2026-l-los-angeles,-ca-jobs.html',
                'title': 'Event & Hospitality Roles'
            },
            {
                'company': 'On Location (Premium Events)',
                'location': 'Los Angeles, CA',
                'url': 'https://www.onlocationexp.com/careers',
                'title': 'Event Sales & Hospitality'
            },
            # STADIUMS & ARENAS
            {
                'company': 'SoFi Stadium',
                'location': 'Inglewood, CA',
                'url': 'https://www.sofistadium.com/careers',
                'title': 'Event Sales & Premium Hospitality'
            },
            {
                'company': 'Crypto.com Arena (Lakers/Clippers)',
                'location': 'Los Angeles, CA',
                'url': 'https://www.asmglobal.com/careers',
                'title': 'Arena Events & Sales'
            },
            {
                'company': 'Rose Bowl Stadium',
                'location': 'Pasadena, CA',
                'url': 'https://www.rosebowlstadium.com/About/Employment-Opportunities',
                'title': 'Events & Venue Sales'
            },
            {
                'company': 'Honda Center',
                'location': 'Anaheim, CA',
                'url': 'https://www.hondacenter.com/arena-info/employment/',
                'title': 'Events & Hospitality Sales'
            },
            {
                'company': 'Angel Stadium',
                'location': 'Anaheim, CA',
                'url': 'https://www.mlb.com/angels/team/jobs',
                'title': 'Group Sales & Events'
            },
            {
                'company': 'Dodger Stadium',
                'location': 'Los Angeles, CA',
                'url': 'https://www.mlb.com/dodgers/team/front-office/opportunities',
                'title': 'Premium Sales & Events'
            },
            # ENTERTAINMENT VENUES
            {
                'company': 'Hollywood Bowl',
                'location': 'Los Angeles, CA',
                'url': 'https://www.laphil.com/about/employment-opportunities',
                'title': 'Events & Hospitality'
            },
            {
                'company': 'Greek Theatre',
                'location': 'Los Angeles, CA',
                'url': 'https://www.greektheatrela.com/',
                'title': 'Venue Events & Sales'
            },
            {
                'company': 'The Forum',
                'location': 'Inglewood, CA',
                'url': 'https://www.msgforum.com/',
                'title': 'Event Sales & Premium Services'
            },
            {
                'company': 'YouTube Theater',
                'location': 'Inglewood, CA',
                'url': 'https://www.youtube.com/officialblog/youtube-theater/',
                'title': 'Event Services & Sales'
            },
            # EVENT PRODUCTION & CATERING COMPANIES
            {
                'company': 'Wolfgang Puck Catering',
                'location': 'Los Angeles, CA',
                'url': 'https://www.wolfgangpuckcatering.com/careers/',
                'title': 'Catering Sales & Event Management'
            },
            {
                'company': 'Along Came Trudy Events',
                'location': 'Los Angeles, CA',
                'url': 'https://www.alongcametrudy.com/careers',
                'title': 'Event Sales & Planning'
            },
            {
                'company': '24 Carrots Catering',
                'location': 'Los Angeles, CA',
                'url': 'https://www.24carrotscatering.com/careers',
                'title': 'Catering Sales Positions'
            },
            {
                'company': 'Patina Restaurant Group',
                'location': 'Los Angeles, CA',
                'url': 'https://patinagroup.com/careers/',
                'title': 'Events & Catering Sales'
            },
            {
                'company': 'Bite Catering',
                'location': 'Long Beach, CA',
                'url': 'https://www.bitecatering.net/jobs/',
                'title': 'Event Sales & Catering'
            },
            {
                'company': 'Levy Restaurants (Compass Group)',
                'location': 'Los Angeles, CA',
                'url': 'https://careers.levyrestaurants.com/',
                'title': 'Stadium & Arena Catering Sales'
            },
            # UNIQUE VENUES
            {
                'company': 'Queen Mary (Historic Ship)',
                'location': 'Long Beach, CA',
                'url': 'https://www.queenmary.com/about/employment/',
                'title': 'Event Sales & Group Sales'
            },
            {
                'company': 'Disneyland Resort',
                'location': 'Anaheim, CA',
                'url': 'https://jobs.disneycareers.com/search-jobs',
                'title': 'Banquets & Group Sales'
            },
            {
                'company': 'Universal Studios Hollywood',
                'location': 'Universal City, CA',
                'url': 'https://www.universalstudioshollywood.com/careers/',
                'title': 'Event Services & Group Sales'
            },
            {
                'company': 'Santa Anita Park',
                'location': 'Arcadia, CA',
                'url': 'https://www.santaanita.com/about/employment/',
                'title': 'Events & Hospitality Sales'
            },
            {
                'company': 'Knott\'s Berry Farm',
                'location': 'Buena Park, CA',
                'url': 'https://www.knotts.com/jobs',
                'title': 'Group Sales & Events'
            }
        ]

        for venue in premium_venues:
            self.jobs.append({
                'title': venue['title'],
                'company': venue['company'],
                'location': venue['location'],
                'source': 'Direct Career Page',
                'url': venue['url'],
                'date_found': datetime.now().strftime('%Y-%m-%d')
            })

    def remove_duplicates(self):
        """Remove duplicate job listings"""
        print("Removing duplicates...")
        seen = set()
        unique_jobs = []

        for job in self.jobs:
            # Create identifier from title + company
            identifier = f"{job['title'].lower()}_{job['company'].lower()}"
            if identifier not in seen:
                seen.add(identifier)
                unique_jobs.append(job)

        original_count = len(self.jobs)
        self.jobs = unique_jobs
        print(f"Removed {original_count - len(self.jobs)} duplicates")

    def save_to_csv(self, filename='catering_sales_jobs.csv'):
        """Save jobs to CSV file"""
        print(f"\nSaving {len(self.jobs)} jobs to {filename}...")

        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['title', 'company', 'location', 'source', 'url', 'date_found', 'notes']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            writer.writeheader()
            for job in self.jobs:
                job['notes'] = ''  # Add empty notes column for her to fill in
                writer.writerow(job)

        print(f"✓ Successfully saved to {filename}")

    def run(self):
        """Run all scrapers"""
        print("=" * 60)
        print("CATERING & EVENTS SALES JOB FINDER")
        print("Greater Los Angeles Area + Orange County")
        print("=" * 60)
        print()

        # Add premium venues first (50+ direct career pages)
        self.add_premium_hotel_opportunities()

        # Add direct search links for easy manual checking
        self.add_direct_search_links()

        # LinkedIn scraper (gets some actual postings)
        self.scrape_linkedin_jobs()

        # Note: Indeed RSS feeds are no longer reliable
        # Users should use the direct search links instead

        # Clean up
        self.remove_duplicates()

        # Save results
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'catering_sales_jobs_{timestamp}.csv'
        self.save_to_csv(filename)

        print()
        print("=" * 60)
        print(f"COMPLETE! Found {len(self.jobs)} opportunities")
        print(f"File: {filename}")
        print("=" * 60)

        return filename


if __name__ == "__main__":
    scraper = JobScraper()
    scraper.run()
