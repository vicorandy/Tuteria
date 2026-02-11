import { NextResponse } from 'next/server';

export async function POST(request: Request) {
    try {
        const body = await request.json();

        // In a real scenario, this would call the automation workflow URL
        // For this demo, we simulate a successful dispatch
        console.log('Dispatching to workflow:', body);

        // Simulate network delay
        await new Promise((resolve) => setTimeout(resolve, 1000));

        // Return a response similar to what the workflow tool would return
        return NextResponse.json({
            status: 'success',
            message: 'Workflow triggered successfully',
            id: `wf_${Math.random().toString(36).substr(2, 9)}`,
            received_payload: body
        });
    } catch (error) {
        return NextResponse.json(
            { status: 'error', message: 'Failed to trigger workflow' },
            { status: 500 }
        );
    }
}
