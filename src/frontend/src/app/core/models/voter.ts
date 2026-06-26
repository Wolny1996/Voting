export interface Voter {
  id: number;
  fullName: string;
  hasVoted: boolean;
}

export interface Vote {
  voterId: number;
  candidateId: number;
}