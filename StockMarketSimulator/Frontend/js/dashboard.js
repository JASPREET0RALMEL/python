checkAuth();

async function loadMarket() {
    
    const table = document.getElementById("market-data");

    if(!table) {
        console.log("market-data element not found");
        return;
    }

    table.innerHTML = "";

     let stocks = await getStockPrice();

     function symbol(stock) {
        const row = document.createElement("tr");

         const color = stock.change >= 0 ? "green" : "red";
         const arrow = stock.change >= 0 ? "▲" : "▼";

        row.innerHTML = `
            <td>${stock.symbol}</td>
            <td>$${stock.price.toFixed(2)}</td>
            <td style="color: ${color}; font-weight: bold;">
            ${arrow} ${Math.abs(stock.change).toFixed(2)}</td>
            <td style="color: ${color}; font-weight: bold;">
            ${stock.changePercent.toFixed(2)}%</td>
        `;

        table.appendChild(row);

     };

    }

loadMarket();

setInterval(loadMarket, 30000); // Refresh every 30 seconds
