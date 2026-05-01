let rows, cols;
let grid = [];
let agent = {x: 0, y: 0};
let totalInferenceSteps = 0;

function initGrid() {
    rows = parseInt(document.getElementById("rows").value);
    cols = parseInt(document.getElementById("cols").value);

    const gridDiv = document.getElementById("grid");
    gridDiv.style.gridTemplateColumns = `repeat(${cols}, 60px)`;
    gridDiv.innerHTML = "";

    grid = [];

    for (let i = 0; i < rows; i++) {
        let row = [];
        for (let j = 0; j < cols; j++) {
            let cell = document.createElement("div");
            cell.className = "cell unknown";
            gridDiv.appendChild(cell);

            row.push({
                pit: Math.random() < 0.2,
                wumpus: Math.random() < 0.1,
                visited: false,
                element: cell
            });
        }
        grid.push(row);
    }

    agent = {x: 0, y: 0};
    totalInferenceSteps = 0;
    document.getElementById("steps").innerText = "0";
    moveAgent();
}

function getPercepts(x, y) {
    let percepts = [];
    let dirs = [[1,0],[-1,0],[0,1],[0,-1]];

    for (let [dx, dy] of dirs) {
        let nx = x + dx;
        let ny = y + dy;

        if (nx >= 0 && ny >= 0 && nx < rows && ny < cols) {
            if (grid[nx][ny].pit) percepts.push("Breeze");
            if (grid[nx][ny].wumpus) percepts.push("Stench");
        }
    }

    return percepts;
}

async function tellKB(x, y, percepts) {
    await fetch("http://127.0.0.1:5000/tell", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({x, y, percepts})
    });
}

async function askKB(x, y) {
    let res = await fetch("http://127.0.0.1:5000/ask", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({x, y})
    });

    return await res.json();
}

async function moveAgent() {
    let cell = grid[agent.x][agent.y];
    cell.visited = true;

    let percepts = getPercepts(agent.x, agent.y);
    document.getElementById("percepts").innerText = percepts.join(", ") || "None";
    document.getElementById("position").innerText = `(${agent.x}, ${agent.y})`;

    await tellKB(agent.x, agent.y, percepts);

    cell.element.className = "cell safe agent";

    let dirs = [[1,0],[-1,0],[0,1],[0,-1]];

    for (let [dx, dy] of dirs) {
        let nx = agent.x + dx;
        let ny = agent.y + dy;

        if (nx >= 0 && ny >= 0 && nx < rows && ny < cols) {
            let result = await askKB(nx, ny);

            totalInferenceSteps += result.steps;
            document.getElementById("steps").innerText = totalInferenceSteps;

            if (result.safe && !grid[nx][ny].visited) {
                agent.x = nx;
                agent.y = ny;
                setTimeout(moveAgent, 700);
                return;
            } else {
                grid[nx][ny].element.classList.add("danger");
            }
        }
    }
}