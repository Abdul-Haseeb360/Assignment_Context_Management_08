from connection import config
from pydantic import BaseModel
from agents import Agent, RunContextWrapper, Runner, function_tool
import asyncio
import rich


class StudentProfile(BaseModel):
    student_id: str
    student_name: str
    current_semester: int
    total_courses: int
    
    
@function_tool()
async def get_student_profile_details(wrapper: RunContextWrapper[StudentProfile]):
    return wrapper.context



student = StudentProfile(
    student_id="STU-456",
    student_name="Hassan Ahmed",
    current_semester=4,
    total_courses=5
)    

Student_Profile_Agent = Agent(
    name="Student_Profile",
    instructions = "You are a helpful assistant, always call the tool to get student profile details.",
    tools=[get_student_profile_details]
)


async def main():
    response = await Runner.run(
        starting_agent= Student_Profile_Agent,
        input="Please provide the student profile details",
        run_config= config,
        context=student
    )
    rich.print(response.final_output)

if __name__ == "__main__":
    asyncio.run(main())

