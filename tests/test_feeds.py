import unittest

from eu_monitor.feeds import html_to_text, parse_feed


ALLOWED = {"www.consilium.europa.eu", "example.org"}


class FeedTests(unittest.TestCase):
    def test_html_entities_are_decoded_exactly_once(self):
        self.assertEqual(html_to_text("&amp;lt;"), "&lt;")
        self.assertEqual(html_to_text("&lt;"), "<")
        self.assertEqual(html_to_text("<p>A&amp;B</p><script>ignore me</script>"), "A&B")

    def test_rss_html_summary_and_allowlist(self):
        content = b"""<?xml version='1.0' encoding='utf-8'?>
        <rss version='2.0'><channel><title>Council &amp; EU</title>
        <item><guid>item-1</guid><title>Annual inflation</title>
        <link>https://www.consilium.europa.eu/item-1</link>
        <description>&lt;p&gt;The EU rate was 3.7% &amp;amp; rising.&lt;/p&gt;&lt;script&gt;bad()&lt;/script&gt;</description>
        <pubDate>Wed, 17 Dec 2026 10:00:00 GMT</pubDate></item>
        <item><guid>item-2</guid><title>Blocked</title>
        <link>https://evil.example/item-2</link><description>text</description></item>
        </channel></rss>"""
        result = parse_feed(content, allowed_item_hosts=ALLOWED)
        self.assertEqual(result.feed_title, "Council & EU")
        self.assertEqual(len(result.items), 1)
        self.assertEqual(len(result.rejections), 1)
        item = result.items[0]
        self.assertEqual(item.item_id, "item-1")
        self.assertEqual(item.summary, "The EU rate was 3.7% & rising.")
        self.assertEqual(item.published.date().isoformat(), "2026-12-17")
        self.assertNotIn("bad()", item.summary)

    def test_atom_alternate_link_and_date(self):
        content = b"""<feed xmlns='http://www.w3.org/2005/Atom'><title>Example</title>
        <entry><id>tag:example.org,2026:1</id><title>Atom item</title>
        <link rel='self' href='https://example.org/feed/1'/>
        <link rel='alternate' href='https://example.org/items/1'/>
        <summary type='html'>&lt;p&gt;Exact text&lt;/p&gt;</summary>
        <published>2026-12-17T10:00:00Z</published></entry></feed>"""
        result = parse_feed(content, allowed_item_hosts=ALLOWED)
        self.assertEqual(len(result.items), 1)
        self.assertEqual(result.items[0].url, "https://example.org/items/1")
        self.assertEqual(result.items[0].summary, "Exact text")
        self.assertEqual(result.items[0].published.date().isoformat(), "2026-12-17")

    def test_dtd_is_rejected_even_after_a_long_comment(self):
        content = b"<!--" + b"x" * 5000 + b"--><!DOCTYPE rss [<!ENTITY xxe SYSTEM 'file:///etc/passwd'>]><rss><channel></channel></rss>"
        with self.assertRaisesRegex(ValueError, "DTD"):
            parse_feed(content, allowed_item_hosts=ALLOWED)

    def test_notification_pagination_flag_is_explicit(self):
        template = b"<feed><title>Notifications</title><moreEntries>%s</moreEntries></feed>"
        more = parse_feed(template % b"true", allowed_item_hosts=ALLOWED)
        self.assertIs(more.metadata["more_entries"], True)
        complete = parse_feed(template % b"false", allowed_item_hosts=ALLOWED)
        self.assertIs(complete.metadata["more_entries"], False)
        invalid = parse_feed(template % b"unknown", allowed_item_hosts=ALLOWED)
        self.assertIsNone(invalid.metadata["more_entries"])
        self.assertEqual(invalid.rejections[0]["reason"], "notification_more_entries_invalid")

    def test_invalid_xml_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Invalid XML"):
            parse_feed(b"<rss><channel>", allowed_item_hosts=ALLOWED)

    def test_non_https_item_url_is_rejected(self):
        content = b"""<rss><channel><item><title>Insecure</title>
        <link>http://example.org/item</link><description>text</description></item></channel></rss>"""
        result = parse_feed(content, allowed_item_hosts=ALLOWED)
        self.assertEqual(result.items, [])
        self.assertEqual(result.rejections[0]["reason"], "item_url_not_allowlisted")


if __name__ == "__main__":
    unittest.main()
