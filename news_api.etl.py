from newsapi import NewsApiClient
import pandas as pd
 
def run_news_etl():


        # NewsAPI Key
        api_key = "c39f1761bf804091898e4c87a3519154"

        # Initialize NewsAPI client
        newsapi = NewsApiClient(api_key=api_key)

        # Fetch news
        news = newsapi.get_everything(
            q='technology',
            language='en',
            sort_by='publishedAt',
            page_size=100
        )

        print(news)

        article_list = []

        for article in news['articles']:
            refined_article = {
                "title": article.get('title'),
                "author": article.get('author'),
                "source": article.get('source', {}).get('name'),
                "description": article.get('description'),
                "url": article.get('url'),
                "published_at": article.get('publishedAt'),
                "content": article.get('content')
            }

            article_list.append(refined_article)

        df = pd.DataFrame(article_list)

        print(f"Total Articles: {len(df)}")

        df.to_csv("/df.to_csv("s3://YOUR_BUCKET_NAME/news_data.csv", index=False)news_data.csv", index=False)

        print("CSV file saved successfully!")
        print(df.head())