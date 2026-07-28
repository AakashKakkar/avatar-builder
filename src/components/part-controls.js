const PART_FIELDS = [
  "style",
  "clothing",
  "facial_hair",
  "eyes",
  "eyebrows",
  "nose",
  "mouth",
  "accessory",
  "necklace",
];

function titleCase(value) {
  if (!value) return "None";
  return value
    .toLowerCase()
    .replaceAll("_", " ")
    .replace(/\b\w/g, (character) => character.toUpperCase());
}

function matchesFilter(value, filter) {
  if (!value || filter === "all") return true;
  if (!value.startsWith("MALE_") && !value.startsWith("FEMALE_")) return true;
  return value.startsWith(`${filter.toUpperCase()}_`);
}

export class PartControls {
  constructor(form, options, defaults, onChange) {
    this.form = form;
    this.options = options;
    this.defaults = defaults;
    this.onChange = onChange;

    form.addEventListener("change", (event) => {
      if (event.target.name === "catalog_gender") {
        this.refreshForFilter();
        this.onChange();
        return;
      }
      if (event.target.name === "top_kind") {
        this.populateTop();
      }
      this.onChange();
    });
  }

  get filter() {
    return this.form.elements.catalog_gender.value;
  }

  populateSelect(field, preferredValue = "", optionsField = field) {
    const select = this.form.elements[field];
    const values = this.options[optionsField].filter((value) => matchesFilter(value, this.filter));
    const selectedValue = values.includes(preferredValue) ? preferredValue : "";
    select.replaceChildren(
      ...values.map((value) => {
        const option = document.createElement("option");
        option.value = value;
        option.textContent = titleCase(value);
        option.selected = value === selectedValue;
        return option;
      }),
    );
  }

  populateTop(preferredValue = "") {
    const kind = this.form.elements.top_kind.value;
    const current = preferredValue || this.form.elements.top.value;
    this.populateSelect("top", current, kind);
    if (!this.form.elements.top.value && this.defaults.top_kind === kind) {
      this.form.elements.top.value = this.defaults.top;
    }
  }

  initialize() {
    this.form.elements.top_kind.value = this.defaults.top_kind;
    this.form.elements.skin_color.value = this.defaults.skin_color;
    PART_FIELDS.forEach((field) => this.populateSelect(field, this.defaults[field]));
    this.populateTop(this.defaults.top);
  }

  refreshForFilter() {
    const current = this.value();
    PART_FIELDS.forEach((field) => this.populateSelect(field, current[field]));
    this.populateTop(current.top);
  }

  reset() {
    this.form.elements.catalog_gender.value = "all";
    this.initialize();
  }

  randomize() {
    PART_FIELDS.forEach((field) => {
      const select = this.form.elements[field];
      select.selectedIndex = Math.floor(Math.random() * select.options.length);
    });
    this.form.elements.top_kind.value = Math.random() > 0.25 ? "hair" : "hat";
    this.populateTop();
    const top = this.form.elements.top;
    top.selectedIndex = Math.floor(Math.random() * top.options.length);
    const skinColors = ["#EDC092", "#FEE4C6", "#D08B5B", "#8D5524", "#F4C2A1"];
    this.form.elements.skin_color.value =
      skinColors[Math.floor(Math.random() * skinColors.length)];
  }

  value() {
    const data = new FormData(this.form);
    data.delete("catalog_gender");
    return Object.fromEntries(data.entries());
  }
}
