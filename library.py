from connection import config
from pydantic import BaseModel
from agents import Agent, RunContextWrapper, Runner, function_tool
import asyncio



class LibraryBook(BaseModel):
    book_id: str
    book_title: str
    author_name: str
    is_available: bool
    
    
@function_tool()
async def get_library_book_details(wrapper: RunContextWrapper[LibraryBook]):
    return wrapper.context


library_book = LibraryBook(
    book_id="BOOK-123",
    book_title="Python Programming",
    author_name="John Smith",
    is_available=True
)

Library_Detail_Agent = Agent(
    name = "Agent",
    instructions="You are a helpful assistant,always call the tool to get library details. ",
    tools=[get_library_book_details]
)

async def main():
    response = await Runner.run(
        starting_agent= Library_Detail_Agent,
        input="Please provide the library book details",
        run_config=config,
        context= library_book
    )
    print(response.final_output)

if __name__ == "__main__":
    asyncio.run(main())
