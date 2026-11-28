%% 06_TaoSineThu_v1.0.m — Tạo file sine thử để đo mức tín hiệu vào I1 (vấn đề #4)
%
% Dự án: Khuếch đại âm thanh 5 W / 8 Ω (DTTT) · Bước 6 · v1.0 · 2026-11-28
%
% Tạo 3 file WAV stereo (L = R giống hệt nhau), mức -0,1 dBFS, 48 kHz / 16-bit:
%   06_Sine_50Hz_0dBFS_v1.0.wav    -> đo bằng VOM (kiểm tra chéo với 100 Hz)
%   06_Sine_100Hz_0dBFS_v1.0.wav   -> đo bằng VOM thường (ACV chính xác ở 50–400 Hz)
%   06_Sine_1000Hz_0dBFS_v1.0.wav  -> đo bằng dao động ký hoặc VOM true-RMS >= 1 kHz
%
% CÁCH CHẠY: tên file bắt đầu bằng số (theo QUY_TAC.md) nên MATLAB không chạy
% được bằng cách gõ tên hoặc bấm Run. Trong Command Window, cd tới thư mục
% chứa file này rồi gõ:
%       eval(fileread('06_TaoSineThu_v1.0.m'))
% File WAV được ghi vào thư mục hiện hành (pwd).
%
% CÁCH DÙNG FILE WAV:
%   - Chép WAV sang chính điện thoại (hoặc dongle) sẽ dùng khi demo, phát trên máy đó.
%   - Giữ nguyên WAV, không đổi sang MP3, không gửi qua Zalo/Messenger (bị nén lại).
%   - Âm lượng media 100%; tắt EQ/Dolby/hiệu ứng, ReplayGain/Normalize, Bluetooth;
%     tắt giới hạn âm lượng an toàn; rút sạc.
%   - Đo Tip–Sleeve (L) và Ring–Sleeve (R): hở mạch và khi có tải (2 × 10 kΩ + A10K).
%   - Ngưỡng đánh giá (mô phỏng v2.2, biến trở max): >= khoảng 0,42 Vrms là đạt 5 W.
%   - Ghi kết quả vào 06_NguyenMau/DoDac/06_DoDac_YYYY-MM-DD.csv

fs     = 48000;            % 48 kHz: tần số gốc của đa số điện thoại, tránh resample
T      = 60;               % thời lượng mỗi file (s)
A      = 10^(-0.1/20);     % -0,1 dBFS ≈ 0,9886: sát 0 dBFS, không tràn khi resample
f_list = [50 100 1000];    % Hz
tFade  = 0.05;             % fade 50 ms đầu/cuối, tránh tiếng "bụp"

t = (0:round(T*fs)-1)' / fs;
nFade = round(tFade*fs);
w = ones(size(t));
w(1:nFade)         = linspace(0, 1, nFade)';
w(end-nFade+1:end) = linspace(1, 0, nFade)';

for f = f_list
    x = A * sin(2*pi*f*t) .* w;
    y = [x x];                                        % stereo, L = R
    ten = sprintf('06_Sine_%dHz_0dBFS_v1.0.wav', f);
    audiowrite(ten, y, fs, 'BitsPerSample', 16);

    % Kiểm tra lại file vừa ghi
    [yk, fsk] = audioread(ten);
    dinh = max(abs(yk(:)));
    fprintf('%-32s fs = %d Hz, %d kenh, dinh = %.4f (%.2f dBFS)\n', ...
            ten, fsk, size(yk, 2), dinh, 20*log10(dinh));
end

% Xem dạng sóng 1 kHz (2 ms đầu sau đoạn fade)
[yk, fsk] = audioread('06_Sine_1000Hz_0dBFS_v1.0.wav');
n0 = nFade + 1;
idx = n0 : n0 + round(0.002*fsk);
figure('Name', 'Sine 1 kHz');
plot((idx - n0) / fsk * 1000, yk(idx, 1));
xlabel('t (ms)'); ylabel('Bien do (FS)'); grid on;
title('06\_Sine\_1000Hz\_0dBFS\_v1.0.wav (kenh L)');
