import httpx
import asyncio

# A free, no-key-required API for testing
URL = "https://api.exchangerate-api.com/v4/latest/USD"

async def get_market_data():
    print("🚀 Scout is fetching live data...")
    
    async with httpx.AsyncClient() as client:
        # We 'await' because the internet can be slow
        response = await client.get(URL)
        
        if response.status_code == 200:
            # Data comes back as a Dictionary
            data = response.json()
            
            usd_to_inr = data['rates']['INR']
            usd_to_eur = data['rates']['EUR']
            usd_to_gbp = data['rates']['GBP']
            
            print(f"✅ 1 USD = {usd_to_inr} INR")
            print(f"✅ 1 USD = {usd_to_eur} EUR")
            print(f"✅ 1 USD = {usd_to_gbp} GBP")

            
            return {"INR": usd_to_inr, "EUR": usd_to_eur, "GBP": usd_to_gbp}
        else:
            print("❌ Failed to reach the server.")

if __name__ == "__main__":
    # This triggers the async function
    asyncio.run(get_market_data())