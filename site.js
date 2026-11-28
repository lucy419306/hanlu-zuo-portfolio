document.querySelectorAll('[data-video]').forEach((region) => {
  const button = region.querySelector('button');
  button.addEventListener('click', () => {
    const video = document.createElement('video');
    video.controls = true;
    video.preload = 'metadata';
    video.playsInline = true;
    video.poster = region.dataset.poster;
    video.src = region.dataset.video;
    video.setAttribute('aria-label', region.dataset.label);
    region.append(video);
    button.remove();
    video.play().catch(() => {});
  }, { once: true });
});
document.querySelectorAll('[data-play-target]').forEach((button) => {
  button.addEventListener('click', () => {
    const trigger = document.querySelector(button.dataset.playTarget);
    if (trigger) trigger.click();
    else document.querySelector(button.dataset.playTarget.replace(' .media-trigger', ' video'))?.play();
  });
});
