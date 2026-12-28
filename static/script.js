document.getElementById('check').addEventListener('click', (e) => {
    e.preventDefault();
    const domainName = document.getElementById('domain').value;
    fetch(`/check/${domainName}`).then(res => res.json()).then(({data, public_suffix}) => {
        document.getElementById('caption').textContent = public_suffix
            ? `${public_suffix} is a public suffix. Try example.${public_suffix}`
            : domainName;
        document.getElementById('subdomain').textContent = data ? data.subdomain : null;
        document.getElementById('rootdomain').textContent = data ? data.root_domain : null;
        document.getElementById('etld').textContent = data?.etld ?? public_suffix ?? '';
        document.getElementById('tld').textContent = data?.tld ?? public_suffix?.split('.').pop() ?? '';
    });
});
