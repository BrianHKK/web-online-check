export function handle(promise) {
    return promise.then(data => {
        return { data };
    }).catch(err => {
        return { err };
    });
}