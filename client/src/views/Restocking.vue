<template>
  <div class="restocking">
    <div class="page-header">
      <h2>{{ t('restocking.title') }}</h2>
      <p>{{ t('restocking.description') }}</p>
    </div>

    <!-- Budget input -->
    <div class="budget-bar">
      <div class="budget-input-group">
        <label class="budget-label">{{ t('restocking.budgetCeiling') }}</label>
        <div class="budget-input-wrap">
          <span class="currency-prefix">$</span>
          <input
            v-model="budgetInput"
            type="number"
            min="0"
            step="1000"
            class="budget-input"
            :placeholder="t('restocking.budgetPlaceholder')"
          />
        </div>
      </div>
      <div class="budget-stats" v-if="recommendations.length">
        <div class="budget-stat">
          <span class="budget-stat-label">{{ t('restocking.recommendationsCount', { count: recommendations.length }) }}</span>
        </div>
        <div class="budget-stat" v-if="budgetCeiling > 0">
          <span class="budget-stat-label">{{ t('restocking.withinBudget', { count: itemsWithinBudget }) }}</span>
        </div>
        <div class="budget-stat">
          <span class="budget-stat-label">{{ t('restocking.totalEstimatedCost') }}:</span>
          <span class="budget-stat-value">${{ formatNumber(totalCost) }}</span>
        </div>
        <div class="budget-stat" v-if="budgetCeiling > 0">
          <span class="budget-stat-label">{{ t('restocking.budgetRemaining') }}:</span>
          <span class="budget-stat-value" :class="budgetRemaining < 0 ? 'over-budget' : 'under-budget'">
            ${{ formatNumber(Math.abs(budgetRemaining)) }}{{ budgetRemaining < 0 ? ' over' : '' }}
          </span>
        </div>
      </div>
    </div>
    <p class="budget-help">{{ budgetCeiling > 0 ? '' : t('restocking.noBudget') }}</p>

    <div v-if="loading" class="loading">{{ t('common.loading') }}</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else-if="!recommendations.length" class="loading">{{ t('restocking.noRecommendations') }}</div>
    <div v-else class="card">
      <div class="table-container">
        <table class="restocking-table">
          <thead>
            <tr>
              <th>#</th>
              <th>{{ t('restocking.table.sku') }}</th>
              <th>{{ t('restocking.table.itemName') }}</th>
              <th>{{ t('restocking.table.warehouse') }}</th>
              <th>{{ t('restocking.table.category') }}</th>
              <th>{{ t('restocking.table.currentStock') }}</th>
              <th>{{ t('restocking.table.daysRemaining') }}</th>
              <th>{{ t('restocking.table.urgency') }}</th>
              <th>{{ t('restocking.table.restockQty') }}</th>
              <th>{{ t('restocking.table.unitCost') }}</th>
              <th>{{ t('restocking.table.estimatedCost') }}</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="(item, index) in recommendations"
              :key="item.sku + item.warehouse"
              :class="getRowClass(index)"
            >
              <td class="rank">{{ index + 1 }}</td>
              <td><code class="sku">{{ item.sku }}</code></td>
              <td>{{ item.name }}</td>
              <td>{{ item.warehouse }}</td>
              <td>{{ item.category }}</td>
              <td class="number">{{ item.quantity_on_hand.toLocaleString() }}</td>
              <td class="number">
                <span :class="getDaysClass(item.days_remaining)">{{ item.days_remaining }}d</span>
              </td>
              <td>
                <span :class="'badge urgency-' + item.urgency">
                  {{ t('restocking.urgency.' + item.urgency) }}
                </span>
              </td>
              <td class="number">{{ item.restock_quantity.toLocaleString() }}</td>
              <td class="number">${{ item.unit_cost.toFixed(2) }}</td>
              <td class="number cost">
                ${{ formatNumber(item.estimated_cost) }}
                <span v-if="budgetCeiling > 0 && !isWithinBudget(index)" class="over-budget-tag">over</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, watch, onMounted } from 'vue'
import { api } from '../api'
import { useFilters } from '../composables/useFilters'
import { useI18n } from '../composables/useI18n'

export default {
  name: 'Restocking',
  setup() {
    const { t } = useI18n()
    const { getCurrentFilters, selectedLocation, selectedCategory } = useFilters()

    const loading = ref(true)
    const error = ref(null)
    const recommendations = ref([])
    const budgetInput = ref('')

    const budgetCeiling = computed(() => {
      const val = parseFloat(budgetInput.value)
      return isNaN(val) || val <= 0 ? 0 : val
    })

    const totalCost = computed(() =>
      recommendations.value.reduce((sum, item) => sum + item.estimated_cost, 0)
    )

    const itemsWithinBudget = computed(() => {
      if (budgetCeiling.value <= 0) return recommendations.value.length
      let running = 0
      let count = 0
      for (const item of recommendations.value) {
        if (running + item.estimated_cost <= budgetCeiling.value) {
          running += item.estimated_cost
          count++
        } else {
          break
        }
      }
      return count
    })

    const budgetRemaining = computed(() => {
      if (budgetCeiling.value <= 0) return 0
      let running = 0
      for (let i = 0; i < itemsWithinBudget.value; i++) {
        running += recommendations.value[i].estimated_cost
      }
      return budgetCeiling.value - running
    })

    const isWithinBudget = (index) => {
      if (budgetCeiling.value <= 0) return true
      return index < itemsWithinBudget.value
    }

    const loadData = async () => {
      try {
        loading.value = true
        error.value = null
        recommendations.value = await api.getRestockingRecommendations(getCurrentFilters())
      } catch (err) {
        console.error('Failed to load restocking recommendations:', err)
        error.value = err.message
      } finally {
        loading.value = false
      }
    }

    watch([selectedLocation, selectedCategory], loadData)
    onMounted(loadData)

    const formatNumber = (num) =>
      Number(num).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })

    const getRowClass = (index) => {
      if (budgetCeiling.value <= 0) return ''
      return index < itemsWithinBudget.value ? 'row-in-budget' : 'row-over-budget'
    }

    const getDaysClass = (days) => {
      if (days <= 15) return 'days critical'
      if (days <= 30) return 'days high'
      if (days <= 60) return 'days medium'
      return 'days low'
    }

    return {
      t, loading, error, recommendations,
      budgetInput, budgetCeiling,
      totalCost, itemsWithinBudget, budgetRemaining,
      isWithinBudget, formatNumber, getRowClass, getDaysClass
    }
  }
}
</script>

<style scoped>
.restocking { padding: 0; }

.budget-bar {
  background: white;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  padding: 1.25rem 1.5rem;
  margin-bottom: 0.5rem;
  display: flex;
  align-items: center;
  gap: 2rem;
  flex-wrap: wrap;
}

.budget-input-group {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.budget-label {
  font-size: 0.875rem;
  font-weight: 600;
  color: #374151;
  white-space: nowrap;
}

.budget-input-wrap {
  display: flex;
  align-items: center;
  border: 1px solid #d1d5db;
  border-radius: 6px;
  overflow: hidden;
}

.currency-prefix {
  padding: 0.5rem 0.75rem;
  background: #f9fafb;
  border-right: 1px solid #d1d5db;
  color: #6b7280;
  font-size: 0.875rem;
}

.budget-input {
  border: none;
  outline: none;
  padding: 0.5rem 0.75rem;
  font-size: 0.875rem;
  width: 180px;
  color: #111827;
}

.budget-input:focus { box-shadow: inset 0 0 0 2px #3b82f6; }

.budget-stats {
  display: flex;
  gap: 1.5rem;
  flex-wrap: wrap;
  align-items: center;
}

.budget-stat {
  display: flex;
  align-items: center;
  gap: 0.375rem;
  font-size: 0.875rem;
}

.budget-stat-label { color: #6b7280; }
.budget-stat-value { font-weight: 700; color: #111827; }
.over-budget  { color: #dc2626; }
.under-budget { color: #059669; }

.budget-help {
  font-size: 0.8rem;
  color: #9ca3af;
  margin-bottom: 1.25rem;
  min-height: 1.2em;
}

.card {
  background: white;
  border-radius: 10px;
  border: 1px solid #e2e8f0;
  overflow: hidden;
}

.restocking-table { width: 100%; border-collapse: collapse; font-size: 0.875rem; }

.restocking-table th {
  background: #f8fafc;
  padding: 0.625rem 0.75rem;
  text-align: left;
  font-size: 0.75rem;
  font-weight: 600;
  color: #475569;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  border-bottom: 1px solid #e2e8f0;
  white-space: nowrap;
}

.restocking-table td {
  padding: 0.625rem 0.75rem;
  border-top: 1px solid #f1f5f9;
  color: #334155;
  vertical-align: middle;
}

.restocking-table tbody tr:hover { background: #f8fafc; }

.row-in-budget  { background: #f0fdf4; }
.row-in-budget:hover  { background: #dcfce7 !important; }
.row-over-budget { opacity: 0.5; }

.rank { color: #94a3b8; font-weight: 600; width: 36px; }
.number { text-align: right; font-variant-numeric: tabular-nums; }
.cost { font-weight: 600; }

.sku {
  font-family: 'Consolas', monospace;
  font-size: 0.8rem;
  background: #f1f5f9;
  padding: 2px 6px;
  border-radius: 3px;
  color: #0f172a;
}

.days { font-weight: 600; font-size: 0.8rem; padding: 2px 6px; border-radius: 4px; }
.days.critical { background: #fee2e2; color: #991b1b; }
.days.high     { background: #fed7aa; color: #92400e; }
.days.medium   { background: #fef9c3; color: #854d0e; }
.days.low      { background: #dcfce7; color: #166534; }

.badge { display: inline-block; padding: 0.2rem 0.6rem; border-radius: 4px; font-size: 0.75rem; font-weight: 600; }
.urgency-critical { background: #fee2e2; color: #991b1b; }
.urgency-high     { background: #fed7aa; color: #92400e; }
.urgency-medium   { background: #fef9c3; color: #854d0e; }
.urgency-low      { background: #dcfce7; color: #166534; }

.over-budget-tag {
  font-size: 0.65rem;
  font-weight: 700;
  color: #dc2626;
  background: #fee2e2;
  padding: 1px 5px;
  border-radius: 3px;
  margin-left: 6px;
  text-transform: uppercase;
}
</style>
