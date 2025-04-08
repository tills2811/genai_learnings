import os
from typing import TypedDict
from typing_extensions import Literal
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from youtube_transcript_api import YouTubeTranscriptApi
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
from pydantic import BaseModel, Field
from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI




os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")
os.environ["LANGSMITH_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")

llm=ChatGroq(model="qwen-2.5-32b")

class State(TypedDict):
    user_message:str
    decision:str
    yt_url: str
    yt_transcription: str = ""
    title: str = ""
    blog_content: str = ""
    final_content:str = ""
  
def deciding_node(state:State):
    """ Decides where to route the query based on the user input."""

    class Route(BaseModel):
        step: Literal["yt","assistant"] = Field(
        None, description="The next step in the routing process"
    )


    route=llm.with_structured_output(Route)

    decision = route.invoke(
        [
            SystemMessage(
                content="Route the user message to yt or assistant."
            ),
            HumanMessage(content=state["user_message"]),
        ]
    )
    
    if (decision.step == "yt"):
            extract_url = llm.invoke([
                    SystemMessage(
                        content="Extract youtube url from user message. Only extract youtube link. Don't add any message."
                    ),
                    HumanMessage(content=state["user_message"]),
                ])
            print(extract_url.content)
            return {"yt_url" : extract_url.content , "decision": "yt"}
            
    
    return {"decision": decision.step}

def route_decision(state: State):
    # Return the node name you want to visit next
    if state["decision"] == "yt":
        return "yt_transcribe"
    elif state["decision"] == "assistant":
        return "assistant"
   

def assistant(state:State):
    
    assistant_reply= llm.invoke(
        [
            SystemMessage(content="You are a helpful assistant."),
            HumanMessage(content=state["user_message"]),
        ]
    )
    return{"final_content" : assistant_reply.content}
    # print(assistant_reply.content)

def yt_transcribe(state: State):
    """Fetches transcript from a given YouTube URL"""
  
    
    video_id = state["yt_url"].replace('https://www.youtube.com/watch?v=', '')

    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        output = '\n'.join([x['text'] for x in transcript])
        print("✅ Transcription fetched successfully.")
    except Exception as e:
        print(f"❌ Error fetching transcript: {e}")
        output = ""

    return {"yt_transcription": output}

def title_generator(state:State):
    """Generates a title based on given video transcription"""

    if not state["yt_transcription"]:
        print("❌ Error: No transcription provided to title_generator")
        return {"title": "No transcription available"}
    
    class Title(BaseModel):
        title: str = Field(
        description="Give a good title for the given video transcription which we can use for a blog"
    )


    title_llm = llm.with_structured_output(Title)

    # Generate queries
    title_agent = title_llm.invoke(
        [
            SystemMessage(content="Generate a title for a given video transcription."),
            HumanMessage(content=f"Here is the video transcription:\n{state['yt_transcription']}"),
        ]
    )

    print("Generated Title:", title_agent.title)
    # print("title_agent:",title_agent)

    return {"title": title_agent.title} 


def blog_content_generator(state: State):
    """Generates a blog without title based on given video transcription."""

    if not state["yt_transcription"]:
        print("❌ Error: No transcription provided to blog_sections_generator")
        return {"blog_content": "No transcription available"}

    try:
   

        blog = llm.invoke(
            [
                SystemMessage(
                    content=(
                        "You are an expert blog writer. Generate a well-structured, engaging blog from the given video transcription. "
                        "Ensure the content is reader-friendly, includes bullet points where necessary, and maintains logical flow. "
                        "Do not include a title."
                        "Do not add too much content just add 2-3 paragraphs."
                    )
                ),
                HumanMessage(
                    content=(
                        "Here is the video transcription:\n"
                        f"{state['yt_transcription']}\n\n"
                        "### Instructions:\n"
                        "- The blog should be structured into paragraphs.\n"
                        "- Use bullet points where appropriate.\n"
                        "- Keep sentences concise and easy to read.\n"
                        "- Maintain a professional yet engaging tone.\n"
                        "- Do not add a title to the blog."
                        "- Do not add too much content just add 2-3 paragraphs.It should not be big content."
                        "- It should be short and crisp."
                    )
                ),
            ]
        )
        print(blog)
        # print("✅ Generated Blog:", blog)
        return {"blog_content": blog.content}

    except Exception as e:
        print(f"❌ Error generating blog: {e}")
        return {"blog_content": "Error generating blog"}
        

def content_aggregator(state:State):
    """Synthesize full content"""

    # Get title and blog content from state
    blog_title = state["title"]
    content = state["blog_content"]

    # Ensure title and content are not empty
    if not blog_title:
        blog_title = "Untitled"
    if not content:
        content = "No blog content available."

    # Format completed sections for final content
    final_content = "\n\n---\n\n".join([blog_title, content])

    return {"final_content": final_content}



blog_generator = StateGraph(State)

blog_generator.add_node("yt_transcribe", yt_transcribe)
blog_generator.add_node("title_generator", title_generator)
blog_generator.add_node("blog_sections_generator", blog_content_generator)
blog_generator.add_node("content_aggregator", content_aggregator)
blog_generator.add_node("deciding_node" , deciding_node)
blog_generator.add_node("assistant" , assistant)


# Define edges
blog_generator.add_edge(START, "deciding_node")
blog_generator.add_conditional_edges("deciding_node", route_decision, {  # Name returned by route_decision : Name of next node to visit
        "yt_transcribe": "yt_transcribe",
        "assistant": "assistant",
    },)
blog_generator.add_edge("yt_transcribe", "title_generator")
blog_generator.add_edge("yt_transcribe", "blog_sections_generator")
blog_generator.add_edge("title_generator", "content_aggregator")
blog_generator.add_edge("blog_sections_generator", "content_aggregator")
blog_generator.add_edge("content_aggregator", END)
blog_generator.add_edge("assistant", END)


# Compile the workflow
blog_generator_worker = blog_generator.compile()

