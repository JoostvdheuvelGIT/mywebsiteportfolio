// Haal de benodigde elementen op
const body = document.body;
const output = document.getElementById('output');
const input = document.getElementById('input');

// Meerdere codes in volgorde
const codes = ['1337', 'cyber', 'root'];
let currentStep = 0;
let lives = 5;

// Voeg een enter-listener toe
input.addEventListener('keypress', function(e) {
    if (e.key === 'Enter') {
        const command = input.value.trim();
        handleCommand(command);
        input.value = '';
    }
});

// Verwerk commando's
function handleCommand(cmd) {
    if (cmd === 'help') {
        appendOutput('Beschikbare commando\'s: hint, crack [code], lives, help');
    } else if (cmd === 'hint') {
        const hints = [
            'Hint voor code 1: Het staat bekend als "leet speak" nummer.',
            'Hint voor code 2: Dit woord staat in onze wereld vaak voor het woord security.',
            'Hint voor code 3: de heilige privilige graal voor hackers .'
        ];
        appendOutput(hints[currentStep]);
    } else if (cmd === 'lives') {
        appendOutput(`Resterende pogingen: ${lives}`);
    } else if (cmd.startsWith('crack')) {
        const parts = cmd.split(' ');
        if (parts[1] === codes[currentStep]) {
            appendOutput(`✅ Correct! Code ${currentStep + 1} gekraakt.`);
            currentStep++;
            if (currentStep >= codes.length) {
                appendOutput('💥 Alle codes gekraakt!');
                showEasterEgg();
            } else {
                appendOutput(`Voer nu code ${currentStep + 1} in.`);
            }
        } else {
            lives--;
            appendOutput(`❌ Fout! Pogingen over: ${lives}`);
            if (lives <= 0) {
                appendOutput('💀 GAME OVER! Je hebt geen pogingen meer.');
                input.disabled = true;
            }
        }
    } else {
        appendOutput(`Onbekend commando: ${cmd}`);
    }
}

// Output toevoegen
function appendOutput(text) {
    output.innerHTML += '\n' + text;
    output.scrollTop = output.scrollHeight; // Scroll automatisch naar beneden
}

// Grote easter egg overlay tonen
function showEasterEgg() {
    const overlay = document.createElement('div');
    overlay.style.position = 'fixed';
    overlay.style.top = 0;
    overlay.style.left = 0;
    overlay.style.width = '100%';
    overlay.style.height = '100%';
    overlay.style.background = '#000';
    overlay.style.color = '#0f0';
    overlay.style.display = 'flex';
    overlay.style.flexDirection = 'column';
    overlay.style.alignItems = 'center';
    overlay.style.justifyContent = 'center';
    overlay.style.fontSize = '3rem';
    overlay.style.textAlign = 'center';
    overlay.style.zIndex = '9999';

    overlay.innerHTML = `
        <h1>🎉 GEHACKT! 🎉</h1>
        <p>NEEM JOOST AAN!</p>
        <p><a href="https://nl.linkedin.com/in/joost-van-den-heuvel-316379262" target="_blank">👉 Bekijk mijn LinkedIn</a></p>
    `;

    body.appendChild(overlay);
}
