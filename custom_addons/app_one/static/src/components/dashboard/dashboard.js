import { Component, onWillStart, proxy } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class PropertyDashboard extends Component {
    static template = "app_one.PropertyDashboard";

    setup() {
        // reactive state: the template re-renders when it changes
        this.state = proxy({ clicks: 0, total: 0 });
        this.orm = useService("orm");

        // runs once, before the first render
        onWillStart(async () => {
            this.state.total = await this.orm.searchCount("property", []);
        });
    }

    increment() {
        this.state.clicks++;
    }
}

// the tag must match the <field name="tag"> of the client action
registry.category("actions").add("app_one.property_dashboard", PropertyDashboard);
