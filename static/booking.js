function updatePrice() {
    const select = document.getElementById('room_select');
    const roomType = select.options[select.selectedIndex].text;
    let price = "0";

    if (roomType.includes("Deluxe King Suite")) price = "60000";
    else if (roomType.includes("Presidential Suite")) price = "35000";
    else if (roomType.includes("Executive Twin Room")) price = "45000";
    else if (roomType.includes("standard")) price = "25000";
    else if(roomType.includes("Confort++"")) price = "45000";
    else if(roomType.includes("confort+"")) price = "35000";
    document.getElementById('display_price').innerText = price + " XAF";
}