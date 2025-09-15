from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional
load_dotenv()

model = ChatOpenAI()

class Review(TypedDict):
    key_themes = Annotated[list[str], "write down all the key themes discussed in the review in the list"]
    sumarray : Annotated[str, "A brief Summary of the review"]
    sentiment : Annotated[str, "Return sentiment of the review either negtive , positive , neutral"]
    pros : Annotated[Optional[list[str]],"Write down all the pros inside a list"]
    cons: Annotated[Optional[list[str]],"Write down all the cons inside a list"]
Structured_model = model.with_structured_output(Review)

result = Structured_model.invoke("""
The Sony WH-1000XM5 are premium wireless noise-canceling headphones that have quickly become a top choice for both travelers and professionals. They are designed with comfort in mind, featuring soft ear pads and a lightweight frame that allows for hours of uninterrupted use.
One of their biggest strengths is active noise cancellation, which ranks among the best in the industry. Low rumbles from trains, airplanes, or air conditioners are almost completely eliminated, creating a peaceful listening environment.
The sound quality is warm and full-bodied, with deep bass, smooth mids, and relaxed treble. This makes them ideal for music, movies, and podcasts, although audiophiles who prefer a more neutral, analytical sound may find them slightly veiled.
Sony also includes plenty of smart features, such as multipoint Bluetooth pairing, wear detection, and a handy “speak-to-chat” mode that pauses playback when you start talking. These add convenience for daily use, especially in work environments.
The battery life is impressive, lasting through a full day of heavy use, and the quick charge option provides hours of playback after just a short top-up. This makes them reliable for travel and long commutes.
However, they are not without drawbacks. The headphones do not fold, which makes them bulkier to carry despite the slim case. The touch controls are responsive but can sometimes misinterpret accidental swipes, particularly in wet conditions.
Another consideration is the premium price tag, which places them above many competitors. While they justify the cost with performance, they may feel expensive for casual listeners.
Overall, the sentiment is strongly positive. The WH-1000XM5 excel at noise cancellation, comfort, and smart functionality, making them one of the best options for frequent travelers, office workers, or anyone who values immersive sound and peace in noisy environments.
""")

print(result)
