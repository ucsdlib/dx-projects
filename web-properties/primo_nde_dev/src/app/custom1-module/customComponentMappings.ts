import {NoResultsAddendumComponent} from '../no-results-addendum/no-results-addendum.component'
import { FindingAidComponent } from '../finding-aid/finding-aid.component';
import { WorldCatComponent } from '../external-search/world-cat.component';
import { BrowzineInfoCardComponent } from '../browzine-info-card/browzine-info-card.component';
import { BrowseContentCardComponent } from '../browse-content-card/browse-content-card.component';
// When we're ready to revisit this component, we'll pick it up here
export const selectorComponentMap = new Map<string, any>([
['nde-expand-options-bottom', NoResultsAddendumComponent],
['nde-record-availability-after', FindingAidComponent],
// ['nde-quick-filters-after', WorldCatComponent],
['nde-journal-home-page-bottom',BrowzineInfoCardComponent],
['nde-browse-home-page-after', BrowseContentCardComponent]
]);