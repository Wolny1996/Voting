import { inject, Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { Vote, Voter } from '../models/voter';

@Injectable({
    providedIn: 'root',
})
export class VotersService {
    private readonly http = inject(HttpClient);

    getVoters(): Observable<Voter[]> {
        return this.http.get<Voter[]>('api/Voters/get-voters');
    }

    addVoter(voterFullName: string): Observable<number> {
        return this.http.post<number>('api/Voters/add-voter', {
            FullName: voterFullName,
        });
    }

    vote(vote: Vote): Observable<void> {
        return this.http.put<void>('api/Voters/voter-voted', vote);
    }
}
