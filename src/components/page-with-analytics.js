import React from "react"
import VisitAnalytics from "./visit-analytics"

export const wrapPageElement = ({ element, props }) => (
  <>
    {element}
    <footer style={{ maxWidth: "48rem", margin: "1rem auto", padding: "0 1rem" }}>
      <VisitAnalytics pathname={props.location.pathname} />
    </footer>
  </>
)
