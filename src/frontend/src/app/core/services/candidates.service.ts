import { inject, Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { Candidate } from '../models/candidate';

@Injectable({
    providedIn: 'root',
})
export class CandidatesService {
    private readonly http = inject(HttpClient);

    getCandidates(): Observable<Candidate[]> {
        return this.http.get<Candidate[]>('api/Candidates/get-candidates');
    }

    addCandidate(voterFullName: string): Observable<number> {
        return this.http.post<number>('api/Candidates/add-candidate', {
            FullName: voterFullName,
        });
    }
}
