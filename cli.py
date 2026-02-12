#!/usr/bin/env python3
"""
Moviesda CLI - Command Line Interface
Use the moviesda database directly from your terminal
"""

import asyncio
import sys
from server import init_database, search_movies, add_movie, scrape_movies_page

def print_banner():
    """Print welcome banner"""
    print("=" * 60)
    print("🎬 MOVIESDA MOVIE SEARCH CLI")
    print("=" * 60)
    print()

def print_menu():
    """Print main menu"""
    print("\n📋 MENU:")
    print("  1. Search for a movie")
    print("  2. Update database from website")
    print("  3. Add movie manually")
    print("  4. View all movies")
    print("  5. Exit")
    print()

async def update_database():
    """Update database from moviesda website"""
    print("\n🌐 Scraping movies from moviesda16.com...")
    print("Please wait...\n")
    
    movies = await scrape_movies_page()
    
    if not movies:
        print("❌ Failed to scrape movies. Check your internet connection.")
        return
    
    print(f"Found {len(movies)} movies on the website")
    print("Adding to database...\n")
    
    added_count = 0
    duplicate_count = 0
    
    for movie in movies:
        try:
            if add_movie(movie['title'], movie['year'], movie['url'], movie['category']):
                added_count += 1
                print(f"✅ Added: {movie['title']} ({movie['year']})")
            else:
                duplicate_count += 1
        except Exception as e:
            print(f"⚠️  Error adding {movie['title']}: {e}")
    
    print(f"\n📊 Summary:")
    print(f"   ✅ New movies added: {added_count}")
    print(f"   ℹ️  Already in database: {duplicate_count}")
    print(f"   📚 Total processed: {len(movies)}")

def search_for_movie():
    """Search for movies"""
    query = input("\n🔍 Enter movie name to search: ").strip()
    
    if not query:
        print("❌ Please enter a search term")
        return
    
    limit_input = input("📊 Max results to show (default 10): ").strip()
    try:
        limit = int(limit_input) if limit_input else 10
    except ValueError:
        limit = 10
    
    print(f"\n🔎 Searching for '{query}'...\n")
    results = search_movies(query, limit)
    
    if not results:
        print(f"❌ No movies found matching '{query}'")
        print("\n💡 Tips:")
        print("   - Try searching with partial name")
        print("   - Check spelling")
        print("   - Update database with option 2")
        return
    
    print(f"✅ Found {len(results)} movie(s):\n")
    print("-" * 60)
    
    for i, movie in enumerate(results, 1):
        print(f"\n{i}. 🎬 {movie['title']}", end="")
        if movie['year']:
            print(f" ({movie['year']})", end="")
        print(f"\n   📁 Category: {movie['category']}")
        print(f"   🔗 Link: {movie['url']}")
        print("-" * 60)

def add_movie_manually():
    """Add a movie manually"""
    print("\n➕ Add New Movie")
    print("-" * 60)
    
    title = input("Movie Title: ").strip()
    if not title:
        print("❌ Title is required")
        return
    
    year_input = input("Year (press Enter to skip): ").strip()
    year = None
    if year_input:
        try:
            year = int(year_input)
        except ValueError:
            print("⚠️  Invalid year, skipping...")
    
    url = input("URL path (e.g., /movie-name-2026/): ").strip()
    if not url:
        print("❌ URL is required")
        return
    
    category = input("Category (default: Tamil): ").strip() or "Tamil"
    
    print("\n📝 Adding movie...")
    try:
        if add_movie(title, year, url, category):
            print(f"✅ Successfully added '{title}' to database!")
        else:
            print(f"⚠️  Movie already exists in database")
    except Exception as e:
        print(f"❌ Error: {e}")

def view_all_movies():
    """View all movies in database"""
    print("\n📚 All Movies in Database")
    print("-" * 60)
    
    # Search with empty string returns all movies
    results = search_movies("", limit=100)
    
    if not results:
        print("❌ No movies in database")
        print("\n💡 Use option 2 to update database from website")
        return
    
    print(f"\nShowing {len(results)} movies:\n")
    
    for i, movie in enumerate(results, 1):
        print(f"{i}. {movie['title']}", end="")
        if movie['year']:
            print(f" ({movie['year']})", end="")
        print()
    
    print(f"\n📊 Total: {len(results)} movies")

async def main():
    """Main CLI loop"""
    # Initialize database
    init_database()
    
    print_banner()
    print("Database initialized ✅\n")
    
    while True:
        print_menu()
        choice = input("Select option (1-5): ").strip()
        
        if choice == "1":
            search_for_movie()
        
        elif choice == "2":
            await update_database()
        
        elif choice == "3":
            add_movie_manually()
        
        elif choice == "4":
            view_all_movies()
        
        elif choice == "5":
            print("\n👋 Goodbye!")
            print("=" * 60)
            break
        
        else:
            print("\n❌ Invalid option. Please choose 1-5")
        
        # Pause before showing menu again
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Exiting... Goodbye!")
        sys.exit(0)
