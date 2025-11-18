from cyber_news_personas.storage import filter_new_articles


def test_filter_new_articles():
    history = {
        "articles": [
            {"id": "1", "url": "http://example.com/a"},
        ]
    }
    articles = [
        {"id": "1", "url": "http://example.com/a"},
        {"id": "2", "url": "http://example.com/b"},
    ]
    new_articles = filter_new_articles(articles, history)
    assert len(new_articles) == 1
    assert new_articles[0]["id"] == "2"
