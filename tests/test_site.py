#!/usr/bin/env python3
"""Offline checks: every local file a page names exists, no inline script or style, and the wall file is sound."""
import json, os, re, unittest
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGES = ('index.html', 'privacy.html', '404.html')
read = lambda p: open(p, encoding='utf-8').read()

class Site(unittest.TestCase):
    def test_local_files_exist(self):
        for page in PAGES:
            for url in re.findall(r'(?:href|src)="([^"]+)"', read(page)):
                if re.match(r'https?:|mailto:|#', url): continue
                path = url.split('?')[0].split('#')[0].replace('/awktoberclips/', '', 1)
                self.assertTrue(os.path.exists(path or 'index.html'), (page, url))
    def test_nothing_inline(self):
        for page in PAGES:
            self.assertNotRegex(read(page), r'<script(?![^>]*src=)|<style|\sstyle=|\son\w+=')
            self.assertIn('FAN PAGE', read(page))
    def test_ids_the_scripts_use(self):
        html = read('index.html')
        for js in ('app.js', 'game.js'):
            for i in re.findall(r"\$\('#([\w-]+)'\)", read(js)): self.assertIn(f'id="{i}"', html)
    def test_wall(self):
        for c in json.loads(read('clips.json'))['clips']:
            self.assertRegex(c['id'], r'^[\w-]{11}$')
            if 'cover' in c: self.assertTrue(os.path.isfile(c['cover']))

if __name__ == '__main__': unittest.main()
