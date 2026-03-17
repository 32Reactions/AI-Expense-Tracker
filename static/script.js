// Set the date input to today on first load so beginners can test quickly.
document.addEventListener("DOMContentLoaded", () => {
    const dateInput = document.getElementById("expense-date");
    if (dateInput && !dateInput.value) {
        const today = new Date();
        const yyyy = today.getFullYear();
        const mm = String(today.getMonth() + 1).padStart(2, "0");
        const dd = String(today.getDate()).padStart(2, "0");
        dateInput.value = `${yyyy}-${mm}-${dd}`;
    }
});
