#!/usr/bin/env python3
"""
Sherlock MVP - Mencari keberadaan username di berbagai platform media sosial secara asinkronus.
"""

import asyncio
import aiohttp
import sys

# Daftar platform target simulasi MVP
PLATFORMS = {
    "GitHub": "https://github.com/{}",
    "Twitter": "https://twitter.com/{}",
    "Instagram": "https://instagram.com/{}",
    "Reddit": "https://reddit.com/user/{}",
    "TikTok": "https://tiktok.com/@{}"
}

async def check_username(session, name, platform, url_template):
    url = url_template.format(name)
    try:
        async with session.get(url, timeout=5, allow_redirects=True) as response:
            # Di MVP ini, status 200 dianggap akun ditemukan
            if response.status == 200:
                return platform, url, True
    except Exception:
        pass
    return platform, url, False

async def main():
    if len(sys.argv) < 2:
        print("Penggunaan: python sherlock_mvp.py <username>")
        return

    username = sys.argv[1]
    print(f"[*] Memulai pencarian username '{username}' di berbagai platform...")

    async with aiohttp.ClientSession() as session:
        tasks = [
            check_username(session, username, platform, template)
            for platform, template in PLATFORMS.items()
        ]
        results = await asyncio.gather(*tasks)

        print("\n[+] Hasil Pencarian:")
        found_count = 0
        for platform, url, found in results:
            if found:
                print(f"  [FOUND] {platform}: {url}")
                found_count += 1
            else:
                print(f"  [-] {platform}: Tidak ditemukan")
        
        print(f"\nSelesai. Ditemukan di {found_count} dari {len(PLATFORMS)} platform.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        # Jalankan contoh default jika dipanggil tanpa argumen
        sys.argv.append("testuser")
    asyncio.run(main())
