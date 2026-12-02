import { Component } from '@angular/core';
import {MatCardModule} from '@angular/material/card';
@Component({
  selector: 'custom-browse-content-card',
  standalone: true,
  imports: [MatCardModule],
  templateUrl: './browse-content-card.component.html',
  styleUrl: './browse-content-card.component.scss'
})
export class BrowseContentCardComponent {

}
