import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { FormBuilder, FormControl, ReactiveFormsModule, Validators } from '@angular/forms';

import { MAT_DIALOG_DATA, MatDialogModule, MatDialogRef } from '@angular/material/dialog';

import { MatFormFieldModule } from '@angular/material/form-field';
import { MatInputModule } from '@angular/material/input';
import { MatButtonModule } from '@angular/material/button';

import { AddElectionParticipantDialogData } from '../../../core/models/add-election-participant-dialog-data';

@Component({
    selector: 'app-add-election-participant',
    standalone: true,
    imports: [
        ReactiveFormsModule,
        MatFormFieldModule,
        MatInputModule,
        MatDialogModule,
        MatButtonModule,
    ],
    templateUrl: './add-election-participant.html',
    styleUrl: './add-election-participant.scss',
    changeDetection: ChangeDetectionStrategy.OnPush,
})
export class AddElectionParticipantComponent {
    private fb = inject(FormBuilder);
    private dialogRef = inject(MatDialogRef<AddElectionParticipantComponent>);
    public readonly data = inject<AddElectionParticipantDialogData>(MAT_DIALOG_DATA);

    protected readonly form = this.fb.nonNullable.group({
        FullName: new FormControl(null, [
            Validators.required,
            Validators.minLength(5),
            Validators.maxLength(200),
        ]),
    });

    save(): void {
        if (this.form.invalid) {
            this.form.markAllAsTouched();
            return;
        }

        this.dialogRef.close(this.form.getRawValue()?.FullName ?? '');
    }

    close(): void {
        this.dialogRef.close();
    }
}
