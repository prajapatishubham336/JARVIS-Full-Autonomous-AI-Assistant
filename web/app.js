'use strict';

const $ = (id) => document.getElementById(id);

let activeController = null;
let recognition = null;
let listening = false;
let processing = false;
let manuallyStopped = true;
let finalTranscript = '';
let interimTranscript = '';
let silenceTimer = null;
let restartTimer = null;
let requestSequence = 0;

const SILENCE_DELAY = 1500;
const RESTART_DELAY = 500;

function setVoiceStatus(status, hint = '') {
  if ($('voiceStatus')) $('voiceStatus').textContent = status;
  if ($('voiceHint')) $('voiceHint').textContent = hint;
}

function setVoiceMode(mode) {
  if ($('voiceConsole')) $('voiceConsole').dataset.state = mode;
  if ($('voiceMode')) $('voiceMode').textContent = mode.toUpperCase().replaceAll('_', ' ');
}

function updateVoiceButton() {
  const button = $('stopBtn');
  if (!button) return;
  if (manuallyStopped) {
    button.textContent = '▶ START JARVIS';
    button.dataset.state = 'stopped';
    button.setAttribute('aria-label', 'Start JARVIS');
    button.title = 'Start JARVIS voice assistant';
  } else {
    button.textContent = '■ STOP JARVIS';
    button.dataset.state = 'running';
    button.setAttribute('aria-label', 'Stop JARVIS');
    button.title = 'Stop JARVIS voice assistant';
  }
}

function clearVoiceTimers() {
  if (silenceTimer) clearTimeout(silenceTimer);
  if (restartTimer) clearTimeout(restartTimer);
  silenceTimer = null;
  restartTimer = null;
}

function stopRecognition() {
  listening = false;
  const oldRecognition = recognition;
  recognition = null;
  if (oldRecognition) {
    oldRecognition.onresult = null;
    oldRecognition.onerror = null;
    oldRecognition.onend = null;
    try { oldRecognition.abort(); } catch (_) { /* already stopped */ }
  }
}

function startJarvis() {
  if (!manuallyStopped) return;
  manuallyStopped = false;
  updateVoiceButton();
  setVoiceStatus('Starting microphone...', 'Allow microphone permission if the browser asks.');
  setVoiceMode('listening');
  if ($('transcript')) $('transcript').textContent = 'Starting microphone...';
  startListening();
}

function stopJarvis() {
  manuallyStopped = true;
  clearVoiceTimers();
  stopRecognition();
  if (activeController) {
    activeController.abort();
    activeController = null;
  }
  requestSequence++;
  processing = false;
  finalTranscript = '';
  interimTranscript = '';
  if ('speechSynthesis' in window) window.speechSynthesis.cancel();
  setVoiceStatus('JARVIS stopped', 'Press START JARVIS to activate the microphone again.');
  setVoiceMode('stopped');
  if ($('transcript')) $('transcript').textContent = 'JARVIS is stopped.';
  updateVoiceButton();
}

function toggleJarvis() {
  if (manuallyStopped) startJarvis();
  else stopJarvis();
}

function addMessage(role, text) {
  const node = document.createElement('div');
  node.className = role === 'user' ? 'user-message' : 'assistant-message';
  const avatar = document.createElement('div');
  avatar.className = 'message-avatar';
  avatar.textContent = role === 'user' ? 'S' : 'J';
  const body = document.createElement('div');
  const name = document.createElement('b');
  name.textContent = role === 'user' ? 'YOU' : 'JARVIS';
  const paragraph = document.createElement('p');
  paragraph.textContent = text;
  body.append(name, paragraph);
  node.append(avatar, body);
  const chat = $('chatWindow');
  if (chat) {
    chat.append(node);
    chat.scrollTop = chat.scrollHeight;
  }
  return paragraph;
}

function activity(agent, tool, message) {
  const feed = $('activityFeed');
  if (!feed) return;
  const item = document.createElement('div');
  item.className = 'feed-item';
  const title = document.createElement('b');
  title.textContent = `${agent} · ${tool}`;
  const paragraph = document.createElement('p');
  paragraph.textContent = message;
  const time = document.createElement('small');
  time.textContent = new Date().toLocaleTimeString();
  item.append(title, paragraph, time);
  feed.prepend(item);
}

async function loadDashboard() {
  try {
    const responses = await Promise.all([
      fetch('/api/health'), fetch('/api/agents'), fetch('/api/tasks')
    ]);
    if (responses.some((response) => !response.ok)) throw new Error('Dashboard API request failed.');
    const [health, agents, tasks] = await Promise.all(responses.map((response) => response.json()));

    if ($('systemStatus')) $('systemStatus').textContent = health.api_key_configured ? 'SYSTEM ONLINE' : 'ADD GROQ KEY';
    if ($('sideStatus')) $('sideStatus').textContent = health.api_key_configured ? 'Connected · Groq' : 'API key required';
    if ($('provider')) $('provider').textContent = health.provider ?? '—';
    if ($('modelName')) $('modelName').textContent = health.model ?? 'Model unavailable';
    if ($('agentCount')) $('agentCount').textContent = Array.isArray(agents) ? agents.length : 0;
    if ($('agentCountBadge')) $('agentCountBadge').textContent = Array.isArray(agents) ? agents.length : 0;
    if ($('taskCount')) $('taskCount').textContent = Array.isArray(tasks) ? tasks.length : 0;

    const agentList = $('agentList');
    if (agentList) {
      agentList.replaceChildren();
      (Array.isArray(agents) ? agents : []).forEach((agent) => {
        const item = document.createElement('div'); item.className = 'agent-item';
        const left = document.createElement('div');
        const name = document.createElement('b'); name.textContent = agent.name ?? 'Agent';
        const desc = document.createElement('small'); desc.textContent = agent.description ?? '';
        left.append(name, desc);
        const status = document.createElement('span'); status.className = 'ready'; status.textContent = 'READY';
        item.append(left, status); agentList.append(item);
      });
      if (!agents?.length) agentList.innerHTML = '<p class="muted">No agents registered.</p>';
    }

    const taskList = $('taskList');
    if (taskList) {
      taskList.replaceChildren();
      (Array.isArray(tasks) ? tasks : []).slice(0, 8).forEach((task) => {
        const item = document.createElement('div'); item.className = 'task-item';
        const left = document.createElement('div');
        const name = document.createElement('b'); name.textContent = task.request ?? 'Untitled mission';
        const date = document.createElement('small'); date.textContent = task.created_at ? new Date(task.created_at).toLocaleString() : '';
        left.append(name, date);
        const status = document.createElement('span'); status.textContent = String(task.status ?? 'unknown').toUpperCase();
        item.append(left, status); taskList.append(item);
      });
      if (!tasks?.length) taskList.innerHTML = '<p class="muted">No missions yet.</p>';
    }
  } catch (error) {
    if ($('systemStatus')) $('systemStatus').textContent = 'BACKEND OFFLINE';
    if ($('sideStatus')) $('sideStatus').textContent = 'Connection failed';
    console.error('Dashboard error:', error);
  }
}

function speak(text) {
  return new Promise((resolve) => {
    if (!('speechSynthesis' in window) || !text.trim() || manuallyStopped) return resolve();
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = /[\u0900-\u097F]/.test(text) ? 'hi-IN' : 'en-IN';
    utterance.rate = 1;
    utterance.pitch = 1;
    utterance.onend = resolve;
    utterance.onerror = resolve;
    window.speechSynthesis.speak(utterance);
  });
}

// Spoken as soon as the command arrives, while the answer is still being generated.
function acknowledgement(command) {
  const request = command.trim().replace(/[.?!]+$/, '')
    .replace(/^(hey |ok |okay )?jarvis[, ]*/i, '')
    .replace(/^(can|could|would) you (please )?/i, '')
    .replace(/^please /i, '');
  if (/^(hi|hello|hey|thanks|thank you|good (morning|afternoon|evening|night))\b/i.test(request)) return '';
  const match = request.match(/^(explain|what is|what are|what's|tell me about|define|describe)( to)?( me)? (.+)$/i);
  if (match && match[4].length <= 60) return `Sure, let me explain ${match[4]}.`;
  return 'Sure, give me a moment.';
}

// After generation: read only short answers; long ones stay on screen.
function spokenReply(answer) {
  const text = answer.replace(/[*_#`>]/g, '').trim();
  if (text.includes('[ERROR]')) return 'Sorry, something went wrong. Please check the screen.';
  if (text.length <= 160 && !text.includes('\n')) return text;
  return 'The details are on your screen.';
}

function updateTranscript() {
  const spoken = `${finalTranscript} ${interimTranscript}`.trim();
  if ($('transcript')) $('transcript').textContent = spoken || 'Listening for your command...';
}

function scheduleCommandSubmission() {
  if (silenceTimer) clearTimeout(silenceTimer);
  silenceTimer = setTimeout(() => {
    silenceTimer = null;
    const command = `${finalTranscript} ${interimTranscript}`.trim();
    if (!manuallyStopped && !processing && command) submitVoiceCommand(command);
  }, SILENCE_DELAY);
}

async function submitVoiceCommand(command) {
  if (!command || processing || manuallyStopped) return;
  processing = true;
  clearVoiceTimers();
  stopRecognition();
  finalTranscript = '';
  interimTranscript = '';
  if ($('transcript')) $('transcript').textContent = 'Command received. Processing...';
  setVoiceStatus('Understanding your command...', 'JARVIS is preparing your task.');
  setVoiceMode('processing');
  await sendMessage(command);
}

async function sendMessage(message) {
  if (!message.trim() || manuallyStopped) { processing = false; return; }
  if (activeController) activeController.abort();
  const controller = new AbortController();
  activeController = controller;
  const thisRequest = ++requestSequence;
  addMessage('user', message);
  const responseNode = addMessage('assistant', '');
  if ($('activityFeed')) $('activityFeed').replaceChildren();
  const spokenAck = speak(acknowledgement(message)); // not awaited, so the request starts at once

  try {
    const response = await fetch('/api/chat', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message }), signal: controller.signal
    });
    if (!response.ok) {
      let detail = 'Request failed';
      try { const data = await response.json(); detail = data.detail || detail; } catch (_) { /* no JSON body */ }
      throw new Error(detail);
    }
    if (!response.body) throw new Error('Server returned an empty response.');

    const reader = response.body.getReader();
    const decoder = new TextDecoder();
    let buffer = '';
    const handleBlock = (block) => {
      if (!block.trim()) return;
      const lines = block.split(/\r?\n/);
      const eventName = lines.find((line) => line.startsWith('event:'))?.slice(6).trim();
      const dataText = lines.filter((line) => line.startsWith('data:')).map((line) => line.slice(5).trim()).join('\n');
      if (!dataText) return;
      let data;
      try { data = JSON.parse(dataText); } catch (_) { console.warn('Invalid SSE data:', dataText); return; }
      if (eventName === 'activity') activity(data.agent ?? 'Agent', data.tool ?? 'Task', data.message ?? '');
      else if (eventName === 'token') {
        responseNode.textContent += data.text ?? '';
        const chat = $('chatWindow'); if (chat) chat.scrollTop = chat.scrollHeight;
      } else if (eventName === 'error') {
        responseNode.textContent += `\n[ERROR] ${data.message ?? 'Unknown error'}`;
      } else if (eventName === 'complete' && !responseNode.textContent.trim() && data.text) {
        responseNode.textContent = data.text;
      }
    };

    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const blocks = buffer.split(/\r?\n\r?\n/);
      buffer = blocks.pop() ?? '';
      blocks.forEach(handleBlock);
    }
    buffer += decoder.decode();
    if (buffer.trim()) handleBlock(buffer);

    if (thisRequest === requestSequence && !manuallyStopped && responseNode.textContent.trim()) {
      setVoiceStatus('JARVIS is speaking...', 'Full details are on the screen. JARVIS will listen again afterward.');
      setVoiceMode('speaking');
      await spokenAck;
      if (thisRequest === requestSequence) await speak(spokenReply(responseNode.textContent));
    }
  } catch (error) {
    if (error.name !== 'AbortError' && thisRequest === requestSequence) {
      responseNode.textContent = `[ERROR] ${error.message}`;
      setVoiceStatus('Something went wrong', 'Check the backend terminal for details.');
      setVoiceMode('error');
      console.error('Chat error:', error);
    }
  } finally {
    if (activeController === controller) activeController = null;
    if (thisRequest === requestSequence) {
      processing = false;
      loadDashboard();
      if (manuallyStopped) {
        setVoiceStatus('JARVIS stopped', 'Press START JARVIS to activate the microphone again.');
        setVoiceMode('stopped');
        if ($('transcript')) $('transcript').textContent = 'JARVIS is stopped.';
        updateVoiceButton();
      } else {
        setVoiceStatus('I’m listening...', 'Speak your next command whenever you are ready.');
        setVoiceMode('listening');
        if ($('transcript')) $('transcript').textContent = 'Listening for your next command...';
        startListening();
      }
    }
  }
}

function startListening() {
  if (manuallyStopped || processing || listening || recognition) return;
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    setVoiceStatus('Speech recognition unavailable', 'Use the latest Google Chrome and allow microphone access.');
    setVoiceMode('error');
    return;
  }
  clearVoiceTimers();
  const current = new SpeechRecognition();
  recognition = current;
  current.lang = 'en-IN';
  current.continuous = true;
  current.interimResults = true;
  current.maxAlternatives = 1;
  finalTranscript = '';
  interimTranscript = '';
  listening = true;
  setVoiceStatus('I’m listening...', 'Speak naturally. I will process your command after you pause.');
  setVoiceMode('listening');
  if ($('transcript')) $('transcript').textContent = 'Listening for your voice...';

  current.onresult = (event) => {
    if (current !== recognition || manuallyStopped) return;
    interimTranscript = '';
    for (let i = event.resultIndex; i < event.results.length; i++) {
      const result = event.results[i];
      const words = result[0]?.transcript ?? '';
      if (result.isFinal) finalTranscript += `${words} `;
      else interimTranscript += words;
    }
    updateTranscript();
    if (`${finalTranscript} ${interimTranscript}`.trim()) scheduleCommandSubmission();
  };

  current.onerror = (event) => {
    if (current !== recognition || manuallyStopped) return;
    if (event.error === 'not-allowed' || event.error === 'service-not-allowed') {
      listening = false;
      recognition = null;
      clearVoiceTimers();
      manuallyStopped = true;
      updateVoiceButton();
      setVoiceStatus('Microphone permission blocked', 'Allow microphone access in Chrome site settings, then press START JARVIS.');
      setVoiceMode('error');
    } else if (!['no-speech', 'aborted'].includes(event.error)) {
      console.warn('Speech recognition error:', event.error);
      setVoiceStatus(`Voice error: ${event.error}`, 'Trying to restart microphone listening.');
    }
  };

  current.onend = () => {
    if (current !== recognition) return;
    listening = false;
    recognition = null;
    if (manuallyStopped || processing) return;
    if (`${finalTranscript} ${interimTranscript}`.trim()) {
      if (!silenceTimer) scheduleCommandSubmission();
      return;
    }
    restartTimer = setTimeout(() => {
      restartTimer = null;
      if (!manuallyStopped && !processing && !recognition && !listening) startListening();
    }, RESTART_DELAY);
  };

  try {
    current.start();
  } catch (error) {
    listening = false;
    recognition = null;
    setVoiceStatus('Could not start microphone', 'Check browser microphone permission, then press START JARVIS again.');
    setVoiceMode('error');
    console.error('Recognition start error:', error);
  }
}

// Attach the one and only START/STOP control after the HTML is parsed.
const voiceButton = $('stopBtn');
if (voiceButton) voiceButton.addEventListener('click', toggleJarvis);
else console.error('JARVIS voice toggle button #stopBtn was not found.');

const refreshButton = $('refreshTasks');
if (refreshButton) refreshButton.addEventListener('click', loadDashboard);

const menuButton = $('menuBtn');
if (menuButton) menuButton.addEventListener('click', () => $('sidebar')?.classList.toggle('open'));

document.addEventListener('visibilitychange', () => {
  if (!document.hidden && !manuallyStopped && !processing && !listening && !recognition) startListening();
});

async function bootJarvis() {
  manuallyStopped = true;
  updateVoiceButton();
  setVoiceStatus('JARVIS is stopped', 'Press START JARVIS whenever you want to give a voice command.');
  setVoiceMode('stopped');
  if ($('transcript')) $('transcript').textContent = 'Press START JARVIS to begin.';
  await loadDashboard();
}

bootJarvis();
setInterval(loadDashboard, 15000);