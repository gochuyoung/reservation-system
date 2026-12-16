{{- define "reservations.labels" -}}
app.kubernetes.io/name: reservations
app.kubernetes.io/instance: {{ .Release.Name }}
app.kubernetes.io/version: {{ .Values.image.tag | quote }}
{{- end }}

{{- define "reservations.selector" -}}
app.kubernetes.io/name: reservations
app.kubernetes.io/instance: {{ .Release.Name }}
{{- end }}

{{- define "reservations.image" -}}
{{ .Values.image.repository }}:{{ required "image.tag is required" .Values.image.tag }}
{{- end }}

{{/* Shared by the app and the migration Job. */}}
{{- define "reservations.securityContext" -}}
runAsNonRoot: true
runAsUser: 10001
allowPrivilegeEscalation: false
readOnlyRootFilesystem: true
capabilities: { drop: [ALL] }
seccompProfile: { type: RuntimeDefault }
{{- end }}
