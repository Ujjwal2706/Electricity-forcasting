// List of all Indian States and UTs
const STATES = [
'Andhra Pradesh','Arunachal Pradesh','Assam','Bihar','Chhattisgarh',
'Goa','Gujarat','Haryana','Himachal Pradesh','Jharkhand',
'Karnataka','Kerala','Madhya Pradesh','Maharashtra','Manipur',
'Meghalaya','Mizoram','Nagaland','Odisha','Punjab',
'Rajasthan','Sikkim','Tamil Nadu','Telangana','Tripura',
'Uttar Pradesh','Uttarakhand','West Bengal',
'Andaman and Nicobar Islands','Chandigarh',
'Dadra and Nagar Haveli and Daman and Diu','Delhi',
'Jammu and Kashmir','Ladakh','Lakshadweep','Puducherry'
];

let chart = null;
let previousPrices = {};


// Run when page loads
document.addEventListener("DOMContentLoaded", function(){

    // Fill states in dropdown
    let stateSelect = document.getElementById("state");

    for(let i = 0; i < STATES.length; i++){
        let option = document.createElement("option");
        option.value = STATES[i];
        option.textContent = STATES[i];
        stateSelect.appendChild(option);
    }

    // Load prices first time
    loadLivePrices();

    // Refresh every 5 seconds
    setInterval(loadLivePrices , 5000);

});



// ---------------- LIVE PRICE FUNCTION ----------------

async function loadLivePrices(){

    try{

        let response = await fetch("http://localhost:5000/live_prices");
        let prices = await response.json();

        let tbody = document.getElementById("price-table-body");
        tbody.innerHTML = "";

        let index = 0;

        for(let state in prices){

            let price = prices[state];

            let prevPrice = previousPrices[state];

            let change = 0;

            if(prevPrice){
                change = (price - prevPrice).toFixed(2);
            }

            let changeClass = "text-success";

            if(change < 0){
                changeClass = "text-danger";
            }

            let row = document.createElement("tr");

            row.style.animationDelay = (index * 0.05) + "s";

            row.innerHTML = `
                <td><strong>${state}</strong></td>
                <td><span class="h5">₹${price}</span> /kWh</td>
                <td>
                    <span class="${changeClass} fw-bold">
                    ${change >= 0 ? "+" : ""}${change}
                    </span>
                </td>
            `;

            tbody.appendChild(row);

            index++;

        }

        previousPrices = prices;

    }

    catch(error){

        console.log("Live price error:", error);

    }

}



// ---------------- PREDICTION FORM ----------------

document.getElementById("predict-form").addEventListener("submit", async function(e){

    e.preventDefault();

    let formData = {

        state: document.getElementById("state").value,

        month: parseInt(document.getElementById("month").value),

        temperature: parseFloat(document.getElementById("temperature").value),

        weather: document.getElementById("weather").value,

        demand: document.getElementById("demand").value
    };



    let submitBtn = e.target.querySelector("button");

    let originalText = submitBtn.innerHTML;

    submitBtn.innerHTML = "Predicting...";
    submitBtn.disabled = true;



    try{

        let response = await fetch("http://localhost:5000/predict_price",{

            method: "POST",

            headers:{
                "Content-Type":"application/json"
            },

            body: JSON.stringify(formData)

        });


        if(!response.ok){
            throw new Error("Server Error " + response.status);
        }

        let result = await response.json();



        // Month names
        let months = [
        "January","February","March","April","May","June",
        "July","August","September","October","November","December"
        ];

        let nextMonth = (formData.month % 12) + 1;

        document.getElementById("next-month-label").textContent =
        months[nextMonth - 1] + " " + new Date().getFullYear();



        // Show result

        document.getElementById("result-state").textContent = formData.state;

        document.getElementById("predicted-price").textContent =
        "₹" + result.predicted_price;

        document.getElementById("prediction-result").style.display = "block";



        // Show graph

        showGraph(result.state , result.last_year_prices);



        // Scroll to result

        document.getElementById("prediction-result")
        .scrollIntoView({behavior:"smooth"});

    }

    catch(error){

        alert("Prediction failed. Make sure backend is running on localhost:5000");

        console.log("Prediction error:", error);

    }

    finally{

        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;

    }

});




// ---------------- GRAPH FUNCTION ----------------

function showGraph(state , prices){

    document.getElementById("graph-title").textContent =
    state + " - Last 12 Months Trend";

    document.getElementById("graph-section").style.display = "block";

    let ctx = document.getElementById("priceChart").getContext("2d");


    if(chart){
        chart.destroy();
    }


    chart = new Chart(ctx , {

        type:"line",

        data:{
            labels:["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],

            datasets:[{

                label:"Price (₹/kWh)",

                data:prices,

                borderColor:"#198754",

                backgroundColor:"rgba(25,135,84,0.1)",

                borderWidth:4,

                fill:true,

                tension:0.4,

                pointBackgroundColor:"#198754",

                pointBorderColor:"#fff",

                pointBorderWidth:3,

                pointRadius:6

            }]
        },

        options:{

            responsive:true,

            maintainAspectRatio:false,

            plugins:{
                legend:{display:false}
            },

            scales:{

                y:{
                    beginAtZero:false,

                    min: Math.min(...prices) - 0.5,

                    max: Math.max(...prices) + 0.5,

                    ticks:{
                        callback:function(value){
                            return "₹" + value;
                        }
                    }
                },

                x:{
                    grid:{display:false}
                }

            },

            animation:{
                duration:1500
            }

        }

    });

}