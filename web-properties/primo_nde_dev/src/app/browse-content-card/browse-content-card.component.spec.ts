import { ComponentFixture, TestBed } from '@angular/core/testing';

import { BrowseContentCardComponent } from './browse-content-card.component';

describe('BrowseContentCardComponent', () => {
  let component: BrowseContentCardComponent;
  let fixture: ComponentFixture<BrowseContentCardComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [BrowseContentCardComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(BrowseContentCardComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
