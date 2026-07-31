'use strict';

/* ==========================================================
   Table Component
   ========================================================== */



/* ==========================================================
   Initialize
   ========================================================== */

function initializeSortableTables() {

    const tables = document.querySelectorAll(
        '.ga-table-sortable'
    );

    tables.forEach(
        initializeTable
    );

}

/* ==========================================================
   Table
   ========================================================== */

function initializeTable(table) {

    const headers = table.querySelectorAll(
        'thead th'
    );

    headers.forEach((header, columnIndex) => {

        if (header.dataset.sort === 'false') {
            return;
        }

        header.classList.add(
            'ga-sortable'
        );

        header.dataset.direction = 'asc';

        header.addEventListener(
            'click',
            () => {

                sortTable(
                    table,
                    columnIndex,
                    header
                );

            }
        );

    });

}

/* ==========================================================
   Sort
   ========================================================== */

function sortTable(
    table,
    columnIndex,
    header
) {

    const tbody = table.tBodies[0];

    if (!tbody) {
        return;
    }

    const rows = Array.from(
        tbody.rows
    );

    const ascending =
        header.dataset.direction === 'asc';

    rows.sort((rowA, rowB) => {

        const valueA = getCellValue(
            rowA.cells[columnIndex]
        );

        const valueB = getCellValue(
            rowB.cells[columnIndex]
        );

        const result = compareValues(
            valueA,
            valueB
        );

        return ascending
            ? result
            : -result;

    });

    rows.forEach(row => {

        tbody.appendChild(row);

    });

    header.dataset.direction =
        ascending
            ? 'desc'
            : 'asc';

}

/* ==========================================================
   Cell Value
   ========================================================== */

function getCellValue(cell) {

    if (!cell) {
        return '';
    }

    if (cell.dataset.sort !== undefined) {

        return cell.dataset.sort.trim();

    }

    return cell.textContent.trim();

}

/* ==========================================================
   Compare
   ========================================================== */

function compareValues(a, b) {

    const numberA = Number(a);
    const numberB = Number(b);

    const isNumberA =
        !Number.isNaN(numberA);

    const isNumberB =
        !Number.isNaN(numberB);

    if (isNumberA && isNumberB) {

        return numberA - numberB;

    }

    return a.localeCompare(
        b,
        undefined,
        {
            numeric: true,
            sensitivity: 'base'
        }
    );

}