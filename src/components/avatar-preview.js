export class AvatarPreview {
  constructor(container, stateElement) {
    this.container = container;
    this.stateElement = stateElement;
  }

  loading() {
    this.container.classList.add("is-loading");
    this.stateElement.classList.remove("is-error");
    this.stateElement.textContent = "Rendering";
  }

  show(svg) {
    this.container.innerHTML = svg;
    this.container.classList.remove("is-loading");
    this.stateElement.classList.remove("is-error");
    this.stateElement.textContent = "Ready";
  }

  error(message) {
    this.container.classList.remove("is-loading");
    this.stateElement.classList.add("is-error");
    this.stateElement.textContent = "Error";
    this.container.innerHTML = `<div class="preview-placeholder">${message}</div>`;
  }
}
