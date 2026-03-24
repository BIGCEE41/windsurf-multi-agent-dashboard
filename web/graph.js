let network = null;
let nodesDS = null;
let edgesDS = null;

async function loadGraphStructure() {
    const res = await fetch("http://127.0.0.1:8000/graph");
    const data = await res.json();

    nodesDS = new vis.DataSet(
        data.nodes.map(n => ({
            id: n.id,
            label: n.label,
            color: {
                researcher: "#4a90e2",
                summarizer: "#7ed321",
                critic: "#d0021b"
            }[n.id] || "#ccc",
            borderWidth: 1
        }))
    );

    edgesDS = new vis.DataSet(
        data.edges.map(e => ({
            from: e.from,
            to: e.to,
            arrows: "to"
        }))
    );

    const container = document.getElementById("graph");
    network = new vis.Network(container, { nodes: nodesDS, edges: edgesDS }, {
        physics: false,
        edges: { smooth: false }
    });
}

function addTimeline(agent, phase, text) {
    const list = document.getElementById("timeline-list");
    const li = document.createElement("li");
    li.textContent = `[${agent}] ${phase.toUpperCase()} ${text || ""}`;
    li.className = phase === "start" ? "timeline-item-start" : "timeline-item-end";
    list.appendChild(li);
    list.scrollTop = list.scrollHeight;
}

function setDetails(text) {
    document.getElementById("details-content").textContent = text || "";
}

function highlightNode(agentId) {
    if (!network) return;
    const update = [];
    nodesDS.forEach(node => {
        update.push({
            id: node.id,
            borderWidth: node.id === agentId ? 4 : 1
        });
    });
    nodesDS.update(update);
}

function setupRunButton() {
    const btn = document.getElementById("run-btn");
    const input = document.getElementById("query-input");

    if (!btn || !input) {
        console.error("Run button or input not found!");
        return;
    }

    btn.addEventListener("click", () => {
        console.log("Run button clicked!");
        const query = input.value.trim();
        console.log("Query:", query);
        
        if (!query) {
            console.error("No query entered!");
            return;
        }

        console.log("Starting research process...");
        document.getElementById("timeline-list").innerHTML = "";
        setDetails("");

        const ws = new WebSocket("ws://127.0.0.1:8000/ws/run");
        
        ws.onopen = () => {
            console.log("WebSocket connected!");
            ws.send(JSON.stringify({ query }));
        };

        ws.onerror = (error) => {
            console.error("WebSocket error:", error);
        };

        ws.onclose = () => {
            console.log("WebSocket closed");
        };

        ws.onmessage = (event) => {
            console.log("WebSocket message received:", event.data);
            const data = JSON.parse(event.data);
            console.log("Parsed data:", data);
            const agent = data.agent;
            const phase = data.phase;

            if (phase === "done") {
                console.log("Process done!");
                addTimeline("system", "done");
                setDetails(data.final_answer || "");
                highlightNode(null);
                ws.close();
                return;
            }

            if (phase === "start") {
                console.log(`${agent} started`);
                addTimeline(agent, phase);
                highlightNode(agent);
            } else if (phase === "end") {
                console.log(`${agent} ended`);
                addTimeline(agent, phase);
                if (data.output) {
                    setDetails(`[${agent.toUpperCase()} OUTPUT]\n\n${data.output}`);
                }
                highlightNode(agent);
            }
        };
    });
}

loadGraphStructure();
setupRunButton();
