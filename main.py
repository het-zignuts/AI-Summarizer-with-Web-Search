from llm import summarize
from search import search_topic
from context import build_context

def main():
    topic=str(input("Enter the topic/question you wanna duscuss: "))
    search_results=search_topic(topic)
    context=build_context(search_results)
    llm_reponse=summarize(topic, context)
    print(llm_reponse)

if __name__=="__main__":
    main()