'use strict';

/* ==========================================================
   Application
   ========================================================== */

document.addEventListener(
    'DOMContentLoaded',
    initializeApplication
);

/* ==========================================================
   Initialize
   ========================================================== */

function initializeApplication() {

    initializeComponents();

    initializePages();

}

/* ==========================================================
   Components
   ========================================================== */

function initializeComponents() {

    initializeNavigation();

    initializeDropdowns();

    initializeTooltips();

    initializeModals();

    initializeSortableTables();

}

/* ==========================================================
   Pages
   ========================================================== */

function initializePages() {

    initializeDashboard();

    initializeMembers();

    initializeReports();

    initializeStatistics();

    initializeSettings();

}