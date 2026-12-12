document.addEventListener("DOMContentLoaded", function () {
    const ureaInput = document.getElementById("calcUrea");
    const dapInput = document.getElementById("calcDap");

    const ureaPriceDisplay = document.getElementById("calcUreaPrice");
    const dapPriceDisplay = document.getElementById("calcDapPrice");
    const totalDisplay = document.getElementById("calcTotal");
    const messageDisplay = document.getElementById("calcMessage");

    if (!ureaInput || !dapInput) {
        console.error("Calculator inputs not found!");
        return;
    }

    let ureaPrice = 0;
    let dapPrice = 0;

    function calculateTotal() {
        const ureaQty = Number(ureaInput.value) || 0;
        const dapQty = Number(dapInput.value) || 0;

        const total = (ureaQty * ureaPrice) + (dapQty * dapPrice);

        totalDisplay.textContent =
            total.toLocaleString("en-US", {
                minimumFractionDigits: 2,
                maximumFractionDigits: 2
            }) + " Birr";
    }

    async function loadPrices() {
        try {
            const response = await fetch("/api/fertilizer-prices/");

            if (!response.ok) {
                throw new Error("API request failed: " + response.status);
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

            if (ureaPrice <= 0 || dapPrice <= 0) {
                throw new Error("Urea or DAP price is missing.");
            }

            ureaPriceDisplay.textContent =
                ureaPrice.toLocaleString("en-US") + " Birr / Quintal";

            dapPriceDisplay.textContent =
                dapPrice.toLocaleString("en-US") + " Birr / Quintal";

            messageDisplay.textContent = "Prices loaded successfully.";
            calculateTotal();

        } catch (error) {
            messageDisplay.textContent =
                "Price loading failed: " + error.message;
            console.error("Calculator error:", error);
        }
    }

    ureaInput.addEventListener("input", calculateTotal);
    dapInput.addEventListener("input", calculateTotal);

    loadPrices();
});
