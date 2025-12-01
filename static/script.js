let currentMode = 'qa';

// DOM elements
const qaModeBtn = document.getElementById('qa-mode');
const createModeBtn = document.getElementById('create-mode');
const modeDescription = document.getElementById('mode-description');
const chatMessages = document.getElementById('chat-messages');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const agentsList = document.getElementById('agents-list');

// Mode descriptions
const modeDescriptions = {
    qa: 'Ask questions to specialized agents about AI development topics.',
    create: 'Describe the agent you want to create, and I\'ll generate the code for you!'
};

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadGeneratedAgents();

    // Event listeners
    qaModeBtn.addEventListener('click', () => switchMode('qa'));
    createModeBtn.addEventListener('click', () => switchMode('create'));
    sendBtn.addEventListener('click', sendMessage);
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
});

function switchMode(mode) {
    currentMode = mode;

    // Update button states
    if (mode === 'qa') {
        qaModeBtn.classList.add('active');
        createModeBtn.classList.remove('active');
    } else {
        createModeBtn.classList.add('active');
        qaModeBtn.classList.remove('active');
    }

    // Update description
    modeDescription.textContent = modeDescriptions[mode];

    // Add system message
    addMessage('system', `Switched to ${mode === 'qa' ? 'Q&A' : 'Create Agent'} mode.`);
}

function addMessage(type, content, agent = null) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type === 'user' ? 'user-message' : 'bot-message'}`;

    if (type === 'user') {
        messageDiv.textContent = content;
    } else {
        if (agent) {
            const agentName = document.createElement('strong');
            agentName.textContent = agent + ':';
            messageDiv.appendChild(agentName);
            messageDiv.appendChild(document.createElement('br'));
        }

        // Handle code blocks
        if (content.includes('```')) {
            const parts = content.split('```');
            parts.forEach((part, index) => {
                if (index % 2 === 0) {
                    // Regular text
                    const p = document.createElement('p');
                    p.textContent = part.trim();
                    if (part.trim()) messageDiv.appendChild(p);
                } else {
                    // Code block
                    const pre = document.createElement('pre');
                    const code = document.createElement('code');
                    // Remove language identifier if present
                    const codeText = part.replace(/^python\n/, '');
                    code.textContent = codeText;
                    pre.appendChild(code);
                    messageDiv.appendChild(pre);
                }
            });
        } else {
            const p = document.createElement('p');
            p.innerHTML = content.replace(/\n/g, '<br>');
            messageDiv.appendChild(p);
        }
    }

    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function sendMessage() {
    const message = userInput.value.trim();
    if (!message) return;

    // Add user message
    addMessage('user', message);
    userInput.value = '';

    // Disable input
    sendBtn.disabled = true;
    sendBtn.textContent = 'Sending...';

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: message,
                mode: currentMode
            })
        });

        const data = await response.json();

        if (data.error) {
            addMessage('system', `Error: ${data.error}`);
        } else {
            addMessage('bot', data.response, data.agent);

            // Reload agents list if in create mode
            if (currentMode === 'create' && data.success) {
                loadGeneratedAgents();
            }
        }
    } catch (error) {
        addMessage('system', `Error: ${error.message}`);
    } finally {
        sendBtn.disabled = false;
        sendBtn.textContent = 'Send';
        userInput.focus();
    }
}

async function loadGeneratedAgents() {
    try {
        const response = await fetch('/agents');
        const data = await response.json();

        if (data.agents && data.agents.length > 0) {
            agentsList.innerHTML = data.agents
                .map(agent => `<span class="agent-tag">📄 ${agent}</span>`)
                .join('');
        } else {
            agentsList.innerHTML = '<span style="color: #999;">No agents generated yet</span>';
        }
    } catch (error) {
        agentsList.innerHTML = '<span style="color: #999;">Error loading agents</span>';
    }
}
