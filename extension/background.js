chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
    if (changeInfo.status === "complete" && tab.url) {

        let url = new URL(tab.url);
        let domain = url.hostname;

        // ❌ FILTER USELESS DOMAINS
        if (
            domain === "newtab" ||
            domain.includes("127.0.0.1") ||
            domain.includes("localhost") ||
            domain === ""
        ) {
            return;
        }

        fetch("http://127.0.0.1:8000/alert", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({domain: domain})
        })
        .then(res => res.json())
        .then(data => {

            // 🔥 SHOW ALERT ONLY FOR SPOOF
            if(data.status === "SUSPICIOUS"){
                chrome.notifications.create({
                    type: "basic",
                    iconUrl: "icon.png",
                    title: "⚠ DNS Warning",
                    message: domain + " may be spoofed!"
                });
            }

        });
    }
});