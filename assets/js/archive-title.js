(() => {
    const segmenter = new Intl.Segmenter();
    const splitText = (text) => Array.from(segmenter.segment(text), ({ segment }) => segment);

    const updates = new Map();
    const pendingUpdates = new Set();
    let frame;
    const scheduleUpdate = (update) => {
        pendingUpdates.add(update);
        if (frame !== undefined) return;
        frame = requestAnimationFrame(() => {
            frame = undefined;
            pendingUpdates.forEach((update) => update());
            pendingUpdates.clear();
        });
    };

    const observer = new ResizeObserver((entries) => {
        for (const { target } of entries) scheduleUpdate(updates.get(target));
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
            display.replaceChildren(...original.cloneNode(true).childNodes);
            const width = title.getBoundingClientRect().width;
            const fits = () => display.getBoundingClientRect().width <= width;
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
            if (!fits()) display.textContent = '...';
            if (!fits()) display.textContent = '';
        };

        title.classList.add('is-measured');
        update();
        updates.set(title, update);
        // A font swap can change the text width while the flex item stays the same size.
        updates.set(display, update);
        observer.observe(title);
        observer.observe(display);
    }

    const updateAll = () => updates.forEach(scheduleUpdate);
    document.fonts.ready.then(updateAll);
    document.fonts.addEventListener('loadingdone', updateAll);
    document.fonts.addEventListener('loadingerror', updateAll);
})();
