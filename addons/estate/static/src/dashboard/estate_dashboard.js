/** @odoo-module **/

import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class EstateDashboard extends Component {
    static template = "estate.Dashboard";

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.state = useState({
            totalCount: 0,
            availableCount: 0,
            soldCount: 0,
            totalValue: 0,
            properties: [],
        });

        onWillStart(async () => {
            await this.loadData();
        });
    }

    async loadData() {
        const allProps = await this.orm.searchRead(
            "estate.property",
            [],
            ["name", "expected_price", "selling_price", "state", "address", "total_area"],
            { order: "id desc" }
        );
        this.state.properties = allProps.slice(0, 10);
        this.state.totalCount = allProps.length;
        this.state.availableCount = allProps.filter((p) =>
            ["new", "offer_received"].includes(p.state)
        ).length;
        this.state.soldCount = allProps.filter((p) => p.state === "sold").length;
        this.state.totalValue = allProps.reduce((sum, p) => sum + (p.expected_price || 0), 0);
    }

    formatNumber(value) {
        return new Intl.NumberFormat("id-ID").format(value || 0);
    }

    openProperties(domain = []) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "Properties",
            res_model: "estate.property",
            views: [
                [false, "list"],
                [false, "form"],
            ],
            domain,
        });
    }

    openProperty(propertyId) {
        this.action.doAction({
            type: "ir.actions.act_window",
            res_model: "estate.property",
            res_id: propertyId,
            views: [[false, "form"]],
        });
    }

    createProperty() {
        this.action.doAction({
            type: "ir.actions.act_window",
            res_model: "estate.property",
            views: [[false, "form"]],
        });
    }
}

registry.category("actions").add("estate.dashboard", EstateDashboard);
