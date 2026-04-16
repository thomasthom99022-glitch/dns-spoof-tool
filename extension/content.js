// ❌ DO NOT RUN ON DASHBOARD
if (
    window.location.hostname === "127.0.0.1" ||
    window.location.hostname === "localhost"
) {
    return;
}

chrome.runtime.onMessage.addListener((msg) => {

    if (msg.type === "ALERT") {

        // avoid duplicate
        if (document.getElementById("dns-warning")) return;

        let div = document.createElement("div");
        div.id = "dns-warning";

        div.innerHTML = "⚠️ WARNING: This website may be SPOOFED";

        div.style.position = "fixed";
        div.style.top = "0";
        div.style.left = "0";
        div.style.width = "100%";
        div.style.background = "red";
        div.style.color = "white";
        div.style.textAlign = "center";
        div.style.padding = "15px";
        div.style.fontSize = "18px";
        div.style.zIndex = "999999";

        document.body.appendChild(div);
    }
});