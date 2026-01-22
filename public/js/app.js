const API_URL = "http://localhost:8000/api";
let currentUser = null;

// Auth Functions
function showRegister() {
  document.getElementById("loginForm").classList.add("hidden");
  document.getElementById("registerForm").classList.remove("hidden");
}

function showLogin() {
  document.getElementById("registerForm").classList.add("hidden");
  document.getElementById("loginForm").classList.remove("hidden");
}

async function register() {
  const nama = document.getElementById("registerNama").value;
  const email = document.getElementById("registerEmail").value;
  const password = document.getElementById("registerPassword").value;

  try {
    const response = await fetch(`${API_URL}/auth/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ nama, email, password }),
    });

    if (response.ok) {
      alert("Registrasi berhasil! Silakan login.");
      showLogin();
    } else {
      const error = await response.json();
      alert("Error: " + error.detail);
    }
  } catch (error) {
    alert("Terjadi kesalahan: " + error.message);
  }
}

async function login() {
  const email = document.getElementById("loginEmail").value;
  const password = document.getElementById("loginPassword").value;

  try {
    const response = await fetch(`${API_URL}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });

    if (response.ok) {
      currentUser = await response.json();
      showMainApp();
    } else {
      alert("Email atau password salah!");
    }
  } catch (error) {
    alert("Terjadi kesalahan: " + error.message);
  }
}

function logout() {
  currentUser = null;
  document.getElementById("authContainer").style.display = "block";
  document.getElementById("mainApp").style.display = "none";
}

function showMainApp() {
  document.getElementById("authContainer").style.display = "none";
  document.getElementById("mainApp").style.display = "block";
  document.getElementById("userName").textContent = currentUser.nama;
  document.getElementById("userEmail").textContent = currentUser.email;
  loadKategori();
  loadLaporan();
  loadDashboard();
}

// Tab Switching
function switchTab(tabName) {
  document
    .querySelectorAll(".tab")
    .forEach((t) => t.classList.remove("active"));
  document
    .querySelectorAll(".tab-content")
    .forEach((t) => t.classList.remove("active"));
  event.target.classList.add("active");
  document.getElementById(tabName + "Tab").classList.add("active");
}

// Kategori Functions
async function loadKategori() {
  try {
    const response = await fetch(`${API_URL}/kategori/${currentUser.id}`);
    const kategori = await response.json();

    let html =
      "<table><tr><th>Kategori</th><th>Deskripsi</th><th>Aksi</th></tr>";
    kategori.forEach((k) => {
      html += `<tr>
                <td>${k.kategori}</td>
                <td>${k.deskripsi || "-"}</td>
                <td><button class="btn-danger" onclick="hapusKategori(${k.id})">Hapus</button></td>
            </tr>`;
    });
    html += "</table>";
    document.getElementById("kategoriList").innerHTML = html;

    // Update select options
    let options = '<option value="">Pilih Kategori</option>';
    kategori.forEach((k) => {
      options += `<option value="${k.id}">${k.kategori}</option>`;
    });
    document.getElementById("pengeluaranKategori").innerHTML = options;
  } catch (error) {
    console.error("Error:", error);
  }
}

async function tambahKategori() {
  const kategori = document.getElementById("kategoriNama").value;
  const deskripsi = document.getElementById("kategoriDeskripsi").value;

  try {
    await fetch(`${API_URL}/kategori/${currentUser.id}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ kategori, deskripsi }),
    });
    document.getElementById("kategoriNama").value = "";
    document.getElementById("kategoriDeskripsi").value = "";
    loadKategori();
  } catch (error) {
    alert("Error: " + error.message);
  }
}

async function hapusKategori(id) {
  if (confirm("Yakin ingin menghapus kategori ini?")) {
    await fetch(`${API_URL}/kategori/${id}`, { method: "DELETE" });
    loadKategori();
  }
}

// Laporan Functions
async function loadLaporan() {
  try {
    const response = await fetch(`${API_URL}/laporan/${currentUser.id}`);
    const laporan = await response.json();

    let html =
      "<table><tr><th>Periode</th><th>Total Pengeluaran</th><th>Aksi</th></tr>";
    laporan.forEach((l) => {
      html += `<tr>
                <td>${l.periode_awal} - ${l.periode_akhir}</td>
                <td>Rp ${parseFloat(l.total_pengeluaran).toLocaleString("id-ID")}</td>
                <td><button onclick="lihatLaporan(${l.id})">Lihat Detail</button></td>
            </tr>`;
    });
    html += "</table>";
    document.getElementById("laporanList").innerHTML = html;

    // Update select options
    let options = '<option value="">Pilih Laporan</option>';
    laporan.forEach((l) => {
      options += `<option value="${l.id}">${l.periode_awal}</option>`;
    });
    document.getElementById("pengeluaranLaporan").innerHTML = options;
  } catch (error) {
    console.error("Error:", error);
  }
}

async function tambahLaporan() {
  const periode_awal = document.getElementById("laporanPeriodeAwal").value;
  const periode_akhir = document.getElementById("laporanPeriodeAkhir").value;

  try {
    await fetch(`${API_URL}/laporan/${currentUser.id}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ periode_awal, periode_akhir }),
    });
    document.getElementById("laporanPeriodeAwal").value = "";
    document.getElementById("laporanPeriodeAkhir").value = "";
    loadLaporan();
  } catch (error) {
    alert("Error: " + error.message);
  }
}

function lihatLaporan(id) {
  document.getElementById("pengeluaranLaporan").value = id;
  switchTab("pengeluaran");
  loadPengeluaran();
}

// Pengeluaran Functions
async function loadPengeluaran() {
  const id_laporan = document.getElementById("pengeluaranLaporan").value;
  if (!id_laporan) return;

  try {
    const response = await fetch(`${API_URL}/pengeluaran/${id_laporan}`);
    const pengeluaran = await response.json();

    const kategoriResp = await fetch(`${API_URL}/kategori/${currentUser.id}`);
    const kategoriList = await kategoriResp.json();

    let html =
      "<table><tr><th>Tanggal</th><th>Kategori</th><th>Jumlah</th><th>Keterangan</th><th>Aksi</th></tr>";
    let total = 0;

    pengeluaran.forEach((p) => {
      const kategori = kategoriList.find((k) => k.id === p.id_kategori);
      total += parseFloat(p.jumlah);

      html += `<tr>
                <td>${p.tanggal}</td>
                <td>${kategori ? kategori.kategori : "-"}</td>
                <td>Rp ${parseFloat(p.jumlah).toLocaleString("id-ID")}</td>
                <td>${p.keterangan || "-"}</td>
                <td><button class="btn-danger" onclick="hapusPengeluaran(${p.id})">Hapus</button></td>
            </tr>`;
    });

    html += `<tr><td colspan="2"><strong>Total</strong></td><td colspan="3"><strong>Rp ${total.toLocaleString("id-ID")}</strong></td></tr></table>`;
    document.getElementById("pengeluaranList").innerHTML = html;
  } catch (error) {
    console.error("Error:", error);
  }
}

async function tambahPengeluaran() {
  const id_laporan = document.getElementById("pengeluaranLaporan").value;
  const id_kategori = document.getElementById("pengeluaranKategori").value;
  const jumlah = document.getElementById("pengeluaranJumlah").value;
  const tanggal = document.getElementById("pengeluaranTanggal").value;
  const keterangan = document.getElementById("pengeluaranKeterangan").value;

  if (!id_laporan || !id_kategori) {
    alert("Pilih laporan dan kategori terlebih dahulu!");
    return;
  }

  try {
    await fetch(`${API_URL}/pengeluaran/${id_laporan}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        id_kategori: parseInt(id_kategori),
        jumlah: parseFloat(jumlah),
        tanggal,
        keterangan,
      }),
    });

    document.getElementById("pengeluaranJumlah").value = "";
    document.getElementById("pengeluaranTanggal").value = "";
    document.getElementById("pengeluaranKeterangan").value = "";

    loadPengeluaran();
    loadLaporan();
    loadDashboard();
  } catch (error) {
    alert("Error: " + error.message);
  }
}

async function hapusPengeluaran(id) {
  if (confirm("Yakin ingin menghapus pengeluaran ini?")) {
    await fetch(`${API_URL}/pengeluaran/${id}`, { method: "DELETE" });
    loadPengeluaran();
    loadLaporan();
    loadDashboard();
  }
}

// Dashboard
async function loadDashboard() {
  try {
    const laporanResp = await fetch(`${API_URL}/laporan/${currentUser.id}`);
    const laporan = await laporanResp.json();

    const kategoriResp = await fetch(`${API_URL}/kategori/${currentUser.id}`);
    const kategori = await kategoriResp.json();

    let totalPengeluaran = 0;
    laporan.forEach((l) => {
      totalPengeluaran += parseFloat(l.total_pengeluaran);
    });

    const html = `
            <div class="stat-card">
                <h3>Total Laporan</h3>
                <div class="value">${laporan.length}</div>
            </div>
            <div class="stat-card">
                <h3>Total Kategori</h3>
                <div class="value">${kategori.length}</div>
            </div>
            <div class="stat-card">
                <h3>Total Pengeluaran</h3>
                <div class="value">Rp ${totalPengeluaran.toLocaleString("id-ID")}</div>
            </div>
        `;
    document.getElementById("stats").innerHTML = html;
  } catch (error) {
    console.error("Error:", error);
  }
}
