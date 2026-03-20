const API_KEY = "PRoZlmYWChz5g24AIPfiVk12krETMLIT";

async function getStockPrice(symbol) {
    const url = `https://financialmodelingprep.com/api/v3/quote/${symbol}?apikey=${API_KEY}`;

    try {
        
        const response = await fetch(url);
        const data = await response.json();
        
        return data;

    } catch (error) {

        console.log("API Error: ", error);
        return null; 
    }
} 