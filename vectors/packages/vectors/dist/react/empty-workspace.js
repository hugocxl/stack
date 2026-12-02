import { createElement, forwardRef } from "react";
export const EmptyWorkspaceVector = /*#__PURE__*/ forwardRef(function EmptyWorkspaceVector({size = 480, color = "currentColor", ...props}, ref) {
  return createElement("svg", {...{"viewBox": "0 0 480 360", "role": "img", "fill": "none", "stroke": "currentColor", "strokeWidth": "1.05", "strokeLinecap": "round", "strokeLinejoin": "round", "xmlns": "http://www.w3.org/2000/svg"}, width: size, height: size * 360 / 480, color, ...props, ref},
    createElement("title", null, "Empty workspace"),
    createElement("desc", null, "An empty folder stands open, its front cover tipped forward to show nothing inside."),
    createElement("path", {"vectorEffect": "non-scaling-stroke", "strokeOpacity": ".9", "d": "M107.78,121.53 113.25,116.41 304.28,211.92 352.03,297.88 346.56,303.00 155.53,207.49 107.78,121.53 M107.78,121.53 155.53,207.49 346.56,303.00 298.80,217.04 107.78,121.53 M350.70,299.61 350.54,301.01 349.67,300.57 350.54,301.01 356.46,298.77 372.22,160.87 252.83,101.17 242.57,80.58 200.78,59.69 194.85,61.93 193.42,62.63 182.15,57.00 176.23,59.24 166.69,142.74 176.23,59.24 188.17,65.21 194.85,61.93 236.64,82.82 246.91,103.42 366.30,163.11 351.16,295.59", "xmlns": "http://www.w3.org/2000/svg"}));
});
