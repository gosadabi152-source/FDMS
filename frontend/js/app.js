document.addEventListener("DOMContentLoaded", function () {
    const themeBtn = document.getElementById("themeBtn");

    if (!themeBtn) {
        console.error("Theme button not found!");
        return;
    }

    themeBtn.addEventListener("click", function () {
        document.body.classList.toggle("dark-theme");

        if (document.body.classList.contains("dark-theme")) {
            themeBtn.textContent = "Light";
        } else {
            themeBtn.textContent = "Dark";
        }
    });
});

// Farmer Registration
document.addEventListener("DOMContentLoaded", function () {
    const farmerForm = document.getElementById("farmerForm");

    if (!farmerForm) return;

    farmerForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const farmerData = {
            farmer_code: document.getElementById("farmer_code").value,
            full_name: document.getElementById("full_name").value,
            phone: document.getElementById("phone").value,
            region: document.getElementById("region").value,
            woreda: document.getElementById("woreda").value,
            kebele: document.getElementById("kebele").value,
            farm_area: document.getElementById("farm_area").value
        };

        try {
            const csrfToken = farmerForm.querySelector(
                '[name="csrfmiddlewaretoken"]'
            ).value;

            const response = await fetch("/api/farmers/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": csrfToken
                },
                body: JSON.stringify(farmerData)
            });

            const result = await response.json();

            if (response.ok) {
                alert("Farmer registered successfully!");
                window.location.reload();
            } else {
                alert("Registration failed: " + JSON.stringify(result));
            }

        } catch (error) {
            alert("Server connection failed!");
            console.error(error);
        }
    });
});

// Edit Farmer Function
async function editFarmer(id) {
    try {
        const response = await fetch(`/api/farmers/${id}/`);
        const farmer = await response.json();

        if (!response.ok) {
            alert("Farmer information not found!");
            return;
        }

        const full_name = prompt("Full Name:", farmer.full_name);
        if (full_name === null) return;

        const phone = prompt("Phone:", farmer.phone);
        if (phone === null) return;

        const region = prompt("Region:", farmer.region);
        if (region === null) return;

        const woreda = prompt("Woreda:", farmer.woreda);
        if (woreda === null) return;

        const kebele = prompt("Kebele:", farmer.kebele);
        if (kebele === null) return;

        const farm_area = prompt("Farm Area:", farmer.farm_area);
        if (farm_area === null) return;

        const updateResponse = await fetch(`/api/farmers/${id}/`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                full_name,
                phone,
                region,
                woreda,
                kebele,
                farm_area
            })
        });

        if (updateResponse.ok) {
            alert("Farmer updated successfully!");
            window.location.reload();
        } else {
            alert("Update failed!");
        }

    } catch (error) {
        alert("Server connection failed!");
        console.error(error);
    }
}

// Delete Farmer Function
async function deleteFarmer(id) {
    const confirmDelete = confirm(
        "Are you sure you want to delete this farmer?"
    );

    if (!confirmDelete) return;

    try {
        const response = await fetch(`/api/farmers/${id}/`, {
            method: "DELETE"
        });

        if (response.ok) {
            alert("Farmer deleted successfully!");
            window.location.reload();
        } else {
            alert("Failed to delete farmer!");
        }

    } catch (error) {
        alert("Server connection failed!");
        console.error(error);
    }
}

// Fertilizer Registration
document.addEventListener("DOMContentLoaded", function () {
    const fertilizerForm = document.getElementById("fertilizerForm");

    if (!fertilizerForm) return;

    fertilizerForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const fertilizerData = {
            name: document.getElementById("fertilizer_name").value,
            fertilizer_code: document.getElementById("fertilizer_code").value,
            product_type: document.getElementById("product_type").value,
            quantity: document.getElementById("fertilizer_quantity").value,
            unit: "Qtl"
        };

        try {
            const response = await fetch("/api/fertilizers/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(fertilizerData)
            });

            const result = await response.json();

            if (response.ok) {
                alert("Fertilizer registered successfully!");
                fertilizerForm.reset();
                window.location.reload();
            } else {
                alert("Registration failed: " + JSON.stringify(result));
            }

        } catch (error) {
            alert("Server connection failed!");
            console.error(error);
        }
    });
});

// Edit Fertilizer
async function editFertilizer(id) {
    try {
        const response = await fetch(`/api/fertilizers/${id}/`);
        const fertilizer = await response.json();

        const name = prompt("Fertilizer Name:", fertilizer.name);
        if (name === null) return;

        const code = prompt("Fertilizer Code:", fertilizer.fertilizer_code);
        if (code === null) return;

        const type = prompt("Product Type (UREA or DAP):", fertilizer.product_type);
        if (type === null) return;

        if (!["UREA", "DAP"].includes(type.toUpperCase())) {
            alert("Product Type UREA ykn DAP ta'uu qaba!");
            return;
        }

        const quantity = prompt("Quantity (Qtl):", fertilizer.quantity);
        if (quantity === null) return;

        const data = {
            name: name,
            fertilizer_code: code,
            product_type: type.toUpperCase(),
            quantity: quantity,
            unit: fertilizer.unit
        };

        const updateResponse = await fetch(`/api/fertilizers/${id}/`, {
            method: "PATCH",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify(data)
        });

        if (updateResponse.ok) {
            alert("Fertilizer updated successfully!");
            window.location.reload();
        } else {
            alert("Update failed: " + JSON.stringify(await updateResponse.json()));
        }
    } catch (error) {
        alert("Server connection failed!");
        console.error(error);
    }
}

// Delete Fertilizer
async function deleteFertilizer(id) {
    if (!confirm("Fertilizer kana haquu barbaaddaa?")) return;

    try {
        const response = await fetch(`/api/fertilizers/${id}/`, {
            method: "DELETE"
        });

        if (response.ok) {
            alert("Fertilizer deleted successfully!");
            window.location.reload();
        } else {
            alert("Delete failed!");
        }
    } catch (error) {
        alert("Server connection failed!");
        console.error(error);
    }
}

// ==================================
// ==================================
// STOCK MANAGEMENT
// ==================================

document.addEventListener("DOMContentLoaded", function () {
    const stockForm = document.getElementById("stockForm");

    if (!stockForm) return;

    loadStockBalance();
    loadStockTransactions();

    stockForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const data = {
            fertilizer: document.getElementById("stock_fertilizer").value,
            transaction_type: document.getElementById("transaction_type").value,
            quantity: document.getElementById("stock_quantity").value,
            description: document.getElementById("stock_description").value
        };

        try {
            const response = await fetch("/api/stock-transactions/", {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (response.ok) {
                alert("Stock transaction saved successfully!");
                stockForm.reset();
                await loadStockBalance();
                await loadStockTransactions();
            } else {
                alert("Error: " + JSON.stringify(result));
            }
        } catch (error) {
            alert("Server connection failed!");
            console.error(error);
        }
    });
});

async function loadStockBalance() {
    const container = document.getElementById("stockBalanceList");
    if (!container) return;

    try {
        const response = await fetch("/api/stock-balance/");
        if (!response.ok) throw new Error("Stock balance loading failed");

        const stocks = await response.json();

        container.innerHTML = stocks.map(stock => `
            <div class="card">
                <h3>${stock.fertilizer_name}</h3>
                <p>Code: ${stock.fertilizer_code}</p>
                <p>Opening Stock: ${stock.opening_stock} ${stock.unit}</p>
                <p>Total IN: ${stock.total_in} ${stock.unit}</p>
                <p>Total OUT: ${stock.total_out} ${stock.unit}</p>
                <strong>Available: ${stock.available_stock} ${stock.unit}</strong>
            </div>
        `).join("");
    } catch (error) {
        container.textContent = "Unable to load stock balance.";
        console.error(error);
    }
}

async function loadStockTransactions() {
    const container = document.getElementById("stockTransactionList");
    if (!container) return;

    try {
        const response = await fetch("/api/stock-transactions/");
        if (!response.ok) throw new Error("Transaction loading failed");

        const transactions = await response.json();

        if (transactions.length === 0) {
            container.textContent = "No stock transactions yet.";
            return;
        }

        container.innerHTML = transactions.map(item => `
            <div class="card">
                <h3>${item.fertilizer_name}</h3>
                <p>Type: ${item.transaction_type}</p>
                <p>Quantity: ${item.quantity} Qtl</p>
                <p>Description: ${item.description || "No description"}</p>
                <p>Date: ${new Date(item.created_at).toLocaleString()}</p>
            </div>
        `).join("");
    } catch (error) {
        container.textContent = "Unable to load transaction history.";
        console.error(error);
    }
}

// ==================================
// DISTRIBUTION MANAGEMENT
// ==================================

document.addEventListener("DOMContentLoaded", function () {
    const distributionForm = document.getElementById("distributionForm");

    if (!distributionForm) return;

    distributionForm.addEventListener("submit", async function (event) {
        event.preventDefault();

        const data = {
            farmer: document.getElementById("distribution_farmer").value,
            fertilizer: document.getElementById("distribution_fertilizer").value,
            quantity: document.getElementById("distribution_quantity").value,
            distribution_date: document.getElementById("distribution_date").value
        };

        const message = document.getElementById("distributionMessage");

        try {
            const response = await fetch("/api/distributions/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (response.ok) {
                message.textContent = "Distribution saved successfully!";
                message.style.color = "green";
                distributionForm.reset();

                setTimeout(function () {
                    window.location.reload();
                }, 1000);
            } else {
                message.textContent = "Error: " + JSON.stringify(result);
                message.style.color = "red";
            }
        } catch (error) {
            message.textContent = "Server connection failed!";
            message.style.color = "red";
            console.error(error);
        }
    });
});

// ===== FERTILIZER PRICE CALCULATOR =====
document.addEventListener("DOMContentLoaded", function () {
    const ureaInput = document.getElementById("calcUrea");
    const dapInput = document.getElementById("calcDap");

    if (!ureaInput || !dapInput) return;

    let ureaPrice = 0;
    let dapPrice = 0;

    const ureaPriceDisplay = document.getElementById("calcUreaPrice");
    const dapPriceDisplay = document.getElementById("calcDapPrice");
    const totalDisplay = document.getElementById("calcTotal");
    const messageDisplay = document.getElementById("calcMessage");

    function calculateTotal() {
        const ureaQty = Math.max(0, Number(ureaInput.value) || 0);
        const dapQty = Math.max(0, Number(dapInput.value) || 0);

        const ureaTotal = ureaQty * ureaPrice;
        const dapTotal = dapQty * dapPrice;
        const total = ureaTotal + dapTotal;

        totalDisplay.textContent =
            total.toLocaleString("en-US", {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            }) + " Birr";

        messageDisplay.textContent = "";
    }

    async function loadFertilizerPrices() {
        try {
            const response = await fetch("/api/fertilizer-prices/");

            if (!response.ok) {
                throw new Error("Could not load fertilizer prices.");
            }

            const prices = await response.json();

            prices.forEach(function (item) {
                if (item.product_type === "UREA") {
                    ureaPrice = Number(item.price_per_quintal);
                }

                if (item.product_type === "DAP") {
                    dapPrice = Number(item.price_per_quintal);
                }
            });

            ureaPriceDisplay.textContent =
                ureaPrice.toLocaleString("en-US") + " Birr / Quintal";

            dapPriceDisplay.textContent =
                dapPrice.toLocaleString("en-US") + " Birr / Quintal";

            calculateTotal();

        } catch (error) {
            messageDisplay.textContent =
                "Price loading failed. Please refresh the page.";
            console.error(error);
        }
    }

    ureaInput.addEventListener("input", calculateTotal);
    dapInput.addEventListener("input", calculateTotal);

    loadFertilizerPrices();
});


