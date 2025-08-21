from connection import config
from pydantic import BaseModel
from agents import Agent, RunContextWrapper, Runner, function_tool
import asyncio

class BankAccount(BaseModel):
    account_number: str
    customer_name: str
    account_balance: float
    account_type: str
    
    
@function_tool()

async def get_bank_account_details(wrapper: RunContextWrapper[BankAccount]):
    return wrapper.context

bank_account = BankAccount(
    account_number="ACC-789456",
    customer_name="Fatima Khan",
    account_balance=75500.50,
    account_type="savings"
)


Account_Detail = Agent(
    name = "Agent",
    instructions="You are a helpful assistant, always call the tool to get bank account details.",
    tools=[get_bank_account_details]
)

async def main():
    result = await Runner.run(
        starting_agent=Account_Detail,
        input="Kindly provide the bank account details",
        run_config=config,
        context=bank_account
    ) 
    print(result.final_output)
    
if __name__ == "__main__":
    asyncio.run(main())    