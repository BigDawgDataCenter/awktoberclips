#!/usr/bin/env python3
"""The clip wall must survive YouTube having a bad night. No network."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
import refresh_clips as r
clip = lambda i: {'id': f'clip{i:07d}', 'title': str(i), 'date': f'2027-01-{i:02d}T00:00:00Z'}
WALL = [clip(i) for i in range(1, 21)]
FEED = WALL[10:]
feed = lambda ch: (f'<feed xmlns="http://www.w3.org/2005/Atom" xmlns:yt="http://www.youtube.com/xml/schemas/2015"><entry><yt:videoId>clip0000001</yt:videoId>'
                   f'<yt:channelId>{ch}</yt:channelId><title>t</title><published>2027-01-01T00:00:00+00:00</published></entry></feed>').encode()

class Wall(unittest.TestCase):
    def test_no_feed_drops_nothing(self):
        clips, added, gone = r.merge(WALL, [], lambda i: False)
        self.assertEqual((len(clips), added, gone), (20, [], []))
    def test_everything_refused_drops_nothing(self):
        self.assertEqual(r.merge(WALL, FEED, lambda i: False)[2], [])
    def test_too_many_at_once_drops_nothing(self):
        live = {c['id'] for c in FEED}
        self.assertEqual(r.merge(WALL, FEED, lambda i: i in live)[2], [])
    def test_one_taken_down_goes(self):
        clips, _, gone = r.merge(WALL, FEED, lambda i: i != WALL[0]['id'])
        self.assertEqual((len(clips), gone), (19, [WALL[0]['id']]))
    def test_feed_of_another_channel_is_refused(self):
        self.assertEqual(len(r.parse_feed(feed(r.CHANNEL))), 1)
        with self.assertRaises(ValueError): r.parse_feed(feed('UCsomebodyelse'))
    def test_waiting_cover_is_used(self):
        xml = feed(r.CHANNEL)
        self.assertNotIn('cover', r.parse_feed(xml)[0])
        self.assertEqual(r.parse_feed(xml.replace(b'clip0000001', b'ludS5BR4fuQ'))[0]['cover'], 'covers/ludS5BR4fuQ.jpg')

if __name__ == '__main__': unittest.main()
