from mcp.server.fastmcp import FastMCP
from datetime import datetime

mcp = FastMCP("mcp-basics")

@mcp.tool()
def ping() -> str:
    """Health Check"""
    return "pong"

@mcp.tool()
def add(a: int,b: int) -> str:
    """Add Two number and retrun the result"""
    return f"Result: {a+b}"

@mcp.tool()
def getDateTime() -> str:
    time = datetime.now().strftime("%d-%m-%Y, %H:%M:%S")
    return f"current time: {time}"
@mcp.tool()
def read_file(filepath: str) -> str:
    """Read and return contents of a text file"""
    try:
        with open(filepath, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: File not found at {filepath}"
    except Exception as e:
        return f"Error: {str(e)}"
@mcp.tool()
def check_bnpl_eligibity(creditScore: int,loanAmount: int) -> str:
    """Check if BNPL is eligible
    Minimum credit score: 650. Maximum loan amount: 50000.
    """
    if creditScore <= 650:
        return f"BNPL is not eligible Score less than 650 Your Score: {creditScore}"
    if loanAmount >= 50000:
        return f"BNPL is not Eligible Loan Amount greater than 50000 Your Score: {loanAmount}"
    return f" :) BNPL Approved for {loanAmount} :)"

if __name__=="__main__":
    mcp.run()
