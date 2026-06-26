import { ComponentFixture, TestBed } from '@angular/core/testing';

import { AddElectionParticipant } from './add-election-participant';

describe('AddElectionParticipant', () => {
    let component: AddElectionParticipant;
    let fixture: ComponentFixture<AddElectionParticipant>;

    beforeEach(async () => {
        await TestBed.configureTestingModule({
            imports: [AddElectionParticipant],
        }).compileComponents();

        fixture = TestBed.createComponent(AddElectionParticipant);
        component = fixture.componentInstance;
        await fixture.whenStable();
    });

    it('should create', () => {
        expect(component).toBeTruthy();
    });
});
