import {
    ChangeDetectionStrategy,
    Component,
    OnInit,
    computed,
    effect,
    inject,
    signal,
} from '@angular/core';

import { Candidate } from '../../../../core/models/candidate';
import { Vote, Voter } from '../../../../core/models/voter';

import { CandidatesService } from '../../../../core/services/candidates.service';
import { VotersService } from '../../../../core/services/voters.service';
import { FormControl, FormGroup, ReactiveFormsModule } from '@angular/forms';
import { AddElectionParticipantComponent } from '../../../../shared/components/add-election-participant/add-election-participant';
import { MatDialog } from '@angular/material/dialog';
import { MatButtonModule } from '@angular/material/button';
import { MatCardModule } from '@angular/material/card';
import { MatDividerModule } from '@angular/material/divider';
import { MatFormFieldModule } from '@angular/material/form-field';
import { MatSelectModule } from '@angular/material/select';
import { MatInputModule } from '@angular/material/input';
import { MatTableModule } from '@angular/material/table';
import { filter, switchMap } from 'rxjs';

@Component({
    selector: 'app-home',
    imports: [
        ReactiveFormsModule,
        MatButtonModule,
        MatCardModule,
        MatDividerModule,
        MatFormFieldModule,
        MatSelectModule,
        MatInputModule,
        MatTableModule,
    ],
    templateUrl: './home.html',
    styleUrls: ['./home.scss'],
    changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Home implements OnInit {
    private dialog = inject(MatDialog);
    private readonly candidatesService = inject(CandidatesService);
    private readonly votersService = inject(VotersService);

    voters = signal<Voter[]>([]);
    candidates = signal<Candidate[]>([]);

    voterDisplayedColumns = ['fullName', 'hasVoted'];
    candidateDisplayedColumns = ['fullName', 'votes'];

    protected readonly form: FormGroup = new FormGroup({
        CandidateId: new FormControl(null),
        VoterId: new FormControl(null),
    });

    protected readonly availableVoters = computed(() =>
        this.voters().filter((voter) => !voter.hasVoted)
    );

    get voterFormControl(): FormControl {
        return this.form.get('VoterId') as FormControl;
    }

    get candidateFormControl(): FormControl {
        return this.form.get('CandidateId') as FormControl;
    }

    constructor() {
        effect(() => {
            const hasAvailableVoters = this.availableVoters().length > 0;

            if (hasAvailableVoters) {
                this.voterFormControl.enable({ emitEvent: false });
            } else {
                this.voterFormControl.disable({ emitEvent: false });
            }
        });
    }

    ngOnInit(): void {
        this.loadCandidates();
        this.loadVoters();
    }

    private loadCandidates(): void {
        this.candidatesService.getCandidates().subscribe({
            next: (response) => {
                this.candidates.set(response);
            },
            error: (error) => {
                console.error('Candidates error:', error);
            },
        });
    }

    private loadVoters(): void {
        this.votersService.getVoters().subscribe({
            next: (response) => {
                this.voters.set(response);
            },
            error: (error) => {
                console.error('Voters error:', error);
            },
        });
    }

    protected castVote(): void {
        this.form.markAllAsTouched();

        if (!this.form.valid) {
            return;
        }

        const data = this.form.getRawValue();

        const model: Vote = {
            voterId: data.VoterId,
            candidateId: data.CandidateId,
        };

        this.votersService.vote(model).subscribe({
            next: () => {
                this.loadCandidates();
                this.loadVoters();
                this.form.reset();
            },
            error: (error) => {
                console.error(error);
            },
        });
    }

    addCandidate(): void {
        this.dialog
            .open(AddElectionParticipantComponent, {
                data: {
                    type: 'candidate',
                },
                panelClass: ['square-dialog'],
                width: '100rem',
            })
            .afterClosed()
            .pipe(
                filter((result): result is string => !!result),
                switchMap((result) => this.candidatesService.addCandidate(result)),
                switchMap(() => this.candidatesService.getCandidates())
            )
            .subscribe({
                next: (candidates) => {
                    this.candidates.set(candidates);
                },
                error: (error) => {
                    console.error(error);
                },
            });
    }

    addVoter(): void {
        this.dialog
            .open(AddElectionParticipantComponent, {
                data: {
                    type: 'voter',
                },
                panelClass: ['square-dialog'],
                width: '100rem',
            })
            .afterClosed()
            .pipe(
                filter((result): result is string => !!result),
                switchMap((result) => this.votersService.addVoter(result)),
                switchMap(() => this.votersService.getVoters())
            )
            .subscribe({
                next: (voters) => {
                    this.voters.set(voters);
                },
                error: (error) => {
                    console.error(error);
                },
            });
    }
}
