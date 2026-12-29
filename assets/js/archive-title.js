(() => {
    const segmenter = new Intl.Segmenter();
    const splitText = (text) => Array.from(segmenter.segment(text), ({ segment }) => segment);

    const authorLimit = 12;
    const authorSuffixLength = 4;
    for (const author of document.querySelectorAll('.archive-author a')) {
        const fullName = author.textContent.trim();
        const characters = splitText(fullName);
        if (characters.length <= authorLimit) continue;

        const prefix = characters.slice(0, authorLimit - authorSuffixLength).join('');
        const suffix = characters.slice(-authorSuffixLength).join('');
        author.textContent = `${prefix}...${suffix}`;
        author.setAttribute('aria-label', fullName);
        author.setAttribute('title', fullName);
    }

    const updates = new Map();
    const observer = new ResizeObserver((entries) => {
        for (const { target } of entries) updates.get(target)();
    });

    for (const title of document.querySelectorAll('.archive-title')) {
        const display = title.querySelector('.archive-title-text');
        const original = display.cloneNode(true);
        const base = original.cloneNode(true);
        base.querySelectorAll('rt, rp').forEach((node) => node.remove());
        const fullTitle = base.textContent;
        // Keep ruby annotations attached to their base text while truncating.
        const parts = Array.from(original.childNodes).flatMap((node) =>
            node.nodeType === Node.TEXT_NODE ? splitText(node.textContent) : [node]
        );
        const characters = splitText(fullTitle);
        const minimumTitle = characters.length > 2
            ? `${characters[0]}...${characters.at(-1)}`
            : fullTitle;

        const update = () => {
            display.textContent = minimumTitle;
            title.style.minWidth = `${display.getBoundingClientRect().width}px`;
            const width = title.getBoundingClientRect().width;
            const fits = () => display.getBoundingClientRect().width <= width;
            display.replaceChildren(...original.cloneNode(true).childNodes);
            if (fits()) {
                title.removeAttribute('aria-label');
                title.removeAttribute('title');
                return;
            }

            title.setAttribute('aria-label', fullTitle);
            title.setAttribute('title', fullTitle);
            for (let count = parts.length - 1; count >= 2; count--) {
                const leading = Math.ceil(count / 2);
                const trailing = count - leading;
                const shortened = [...parts.slice(0, leading), '...', ...parts.slice(-trailing)];
                display.replaceChildren(...shortened.map((part) =>
                    typeof part === 'string' ? part : part.cloneNode(true)
                ));
                if (fits()) return;
            }
            display.textContent = minimumTitle;
        };

        updates.set(title, update);
        observer.observe(title);
    }

    document.fonts.ready.then(() => updates.forEach((update) => update()));
    document.fonts.addEventListener('loadingdone', () => updates.forEach((update) => update()));
})();
