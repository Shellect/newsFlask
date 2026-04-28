import { createRoot } from "react-dom/client";
import { createElement } from "react";
import NewsTable from "./news.jsx";

let rootElement = document.getElementById("root");
let rootComponent = createRoot(rootElement);

rootComponent.render(<NewsTable />);